import { PrismaClient, Prisma } from '@prisma/client';
import { AssetManifestSchema, MonsterDocumentSchema, type PartCategory } from '@monsterforge/shared';
import type {
  AssetQuery,
  AssetRow,
  AssetUpsert,
  ProjectCreate,
  ProjectRow,
  ProjectQuery,
  ProjectUpdate,
  Repository,
} from './Repository.js';

type DbAsset = Prisma.AssetGetPayload<object>;
type DbProject = Prisma.ProjectGetPayload<object>;

const toAsset = (a: DbAsset): AssetRow => ({
  id: a.id,
  name: a.name,
  category: a.category as PartCategory,
  tags: a.tags,
  source: a.source,
  manifest: AssetManifestSchema.parse(a.manifest),
  modelKey: a.modelKey,
  previewKey: a.previewKey,
  createdAt: a.createdAt,
  updatedAt: a.updatedAt,
});

const toProject = (p: DbProject): ProjectRow => ({
  id: p.id,
  name: p.name,
  description: p.description,
  document: MonsterDocumentSchema.parse(p.document),
  partCount: p.partCount,
  thumbnailKey: p.thumbnailKey,
  ownerId: p.ownerId,
  visibility: p.visibility === 'public' ? 'public' : 'private',
  remix: p.remix === 'allowed_with_attribution' ? 'allowed_with_attribution' : 'disabled',
  inGallery: p.inGallery,
  showAttribution: p.showAttribution,
  publishedAt: p.publishedAt,
  remixOf: (p.remixOf as unknown as ProjectRow['remixOf']) ?? null,
  moderation: (p.moderation as unknown as ProjectRow['moderation']) ?? null,
  createdAt: p.createdAt,
  updatedAt: p.updatedAt,
});

/** JSON columns need explicit casts; null must become Prisma.JsonNull. */
// eslint-disable-next-line @typescript-eslint/no-explicit-any
function json<T extends ProjectUpdate>(data: T): any {
  const out: Record<string, unknown> = { ...data };
  for (const k of ['remixOf', 'moderation'] as const) {
    if (k in data) out[k] = data[k] === null ? Prisma.JsonNull : (data[k] as unknown as Prisma.InputJsonValue);
  }
  return out;
}

/** PostgreSQL persistence via Prisma. Enabled when DATABASE_URL is set. */
export class PrismaRepository implements Repository {
  readonly kind = 'postgres' as const;
  private readonly db = new PrismaClient();

  async connect() {
    await this.db.$connect();
    return this;
  }

  assets = {
    list: async (query: AssetQuery = {}) => {
      const q = query.q?.trim();
      const rows = await this.db.asset.findMany({
        where: {
          ...(query.category ? { category: query.category } : {}),
          ...(q
            ? {
                OR: [
                  { name: { contains: q, mode: 'insensitive' } },
                  { id: { contains: q.toLowerCase() } },
                  { tags: { has: q.toLowerCase() } },
                ],
              }
            : {}),
        },
        orderBy: [{ category: 'asc' }, { name: 'asc' }],
      });
      return rows.map(toAsset);
    },
    get: async (id: string) => {
      const row = await this.db.asset.findUnique({ where: { id } });
      return row ? toAsset(row) : null;
    },
    upsert: async (row: AssetUpsert) => {
      const data = {
        name: row.name,
        category: row.category,
        tags: row.tags,
        source: row.source,
        manifest: row.manifest as unknown as Prisma.InputJsonValue,
        modelKey: row.modelKey,
        previewKey: row.previewKey,
      };
      return toAsset(
        await this.db.asset.upsert({ where: { id: row.id }, create: { id: row.id, ...data }, update: data }),
      );
    },
    delete: async (id: string) => {
      await this.db.asset.deleteMany({ where: { id } });
    },
    ids: async () => (await this.db.asset.findMany({ select: { id: true } })).map((a) => a.id),
  };

  projects = {
    list: async () => (await this.db.project.findMany({ orderBy: { updatedAt: 'desc' } })).map(toProject),
    query: async (q: ProjectQuery) =>
      (await this.db.project.findMany({ where: { ownerId: q.ownerId, visibility: q.visibility, inGallery: q.inGallery }, orderBy: { updatedAt: 'desc' } })).map(toProject),
    get: async (id: string) => {
      const row = await this.db.project.findUnique({ where: { id } });
      return row ? toProject(row) : null;
    },
    create: async (data: ProjectCreate) =>
      toProject(
        await this.db.project.create({
          data: { ...json(data), document: data.document as unknown as Prisma.InputJsonValue },
        }),
      ),
    update: async (id: string, data: ProjectUpdate) => {
      try {
        return toProject(
          await this.db.project.update({
            where: { id },
            data: {
              ...json(data),
              document: data.document ? (data.document as unknown as Prisma.InputJsonValue) : undefined,
            },
          }),
        );
      } catch (err) {
        if (err instanceof Prisma.PrismaClientKnownRequestError && err.code === 'P2025') return null;
        throw err;
      }
    },
    delete: async (id: string) => (await this.db.project.deleteMany({ where: { id } })).count > 0,
    count: async () => this.db.project.count(),
  };

  async close() {
    await this.db.$disconnect();
  }
}
