/**
 * MonsterForge shared contract.
 *
 * Everything that crosses the client/server boundary — or the Blender → web
 * asset pipeline — is defined here once, as a zod schema plus its inferred type.
 */
import { z } from 'zod';

/* ------------------------------------------------------------------ */
/* Primitives                                                          */
/* ------------------------------------------------------------------ */

export const Vec3Schema = z.tuple([z.number(), z.number(), z.number()]);
export type Vec3 = z.infer<typeof Vec3Schema>;

export const PART_CATEGORIES = [
  'body',
  'head',
  'eyes',
  'mouth',
  'horns',
  'ears',
  'nose',
  'fins',
  'arms',
  'legs',
  'wings',
  'tail',
  'spikes',
  'special',
  'armor',
  'accessories',
] as const;
export const PartCategorySchema = z.enum(PART_CATEGORIES);
export type PartCategory = z.infer<typeof PartCategorySchema>;

export const CATEGORY_INFO: Record<PartCategory, { label: string; hint: string }> = {
  body: { label: 'Bodies', hint: 'The core every creature is built on' },
  head: { label: 'Heads', hint: 'Skulls, domes and snouts' },
  eyes: { label: 'Eyes', hint: 'Orbs, stalks and compound eyes' },
  mouth: { label: 'Jaws', hint: 'Tusks, mandibles and maws' },
  horns: { label: 'Horns', hint: 'Spires, ram horns and antlers' },
  ears: { label: 'Ears', hint: 'Bat, elf, fin and tattered ears' },
  nose: { label: 'Noses', hint: 'Trunks, snouts and sensory organs' },
  fins: { label: 'Fins & crests', hint: 'Sails, frills, combs and gill fans' },
  arms: { label: 'Arms', hint: 'Limbs, claws and tentacles' },
  legs: { label: 'Legs', hint: 'Pillars, hooks and digitigrade legs' },
  wings: { label: 'Wings', hint: 'Membranes and fins' },
  tail: { label: 'Tails', hint: 'Whips, clubs and stingers' },
  spikes: { label: 'Spikes', hint: 'Dorsal ridges and plates' },
  special: { label: 'Special', hint: 'Tentacles, crystals, gills, shells and oddities' },
  armor: { label: 'Armor', hint: 'Plates, helms, bracers and natural armour' },
  accessories: { label: 'Gear', hint: 'Weapons, shields, trophies and machinery' },
};

/* ------------------------------------------------------------------ */
/* Materials                                                           */
/* ------------------------------------------------------------------ */

export const MATERIAL_PRESETS = [
  'flesh',
  'scales',
  'chitin',
  'bone',
  'metal',
  'slime',
  'obsidian',
  'glow',
] as const;
export const MaterialPresetSchema = z.enum(MATERIAL_PRESETS);
export type MaterialPreset = z.infer<typeof MaterialPresetSchema>;

export interface MaterialPresetDef {
  label: string;
  color: string;
  roughness: number;
  metalness: number;
  clearcoat: number;
  emissive: number;
}

export const MATERIAL_PRESET_DEFS: Record<MaterialPreset, MaterialPresetDef> = {
  flesh: { label: 'Flesh', color: '#b5655a', roughness: 0.62, metalness: 0, clearcoat: 0.15, emissive: 0 },
  scales: { label: 'Scales', color: '#4f7a4a', roughness: 0.42, metalness: 0.05, clearcoat: 0.5, emissive: 0 },
  chitin: { label: 'Chitin', color: '#3b2f4a', roughness: 0.22, metalness: 0.15, clearcoat: 1, emissive: 0 },
  bone: { label: 'Bone', color: '#d8cdb2', roughness: 0.78, metalness: 0, clearcoat: 0, emissive: 0 },
  metal: { label: 'Forged metal', color: '#8d939c', roughness: 0.32, metalness: 0.95, clearcoat: 0, emissive: 0 },
  slime: { label: 'Slime', color: '#6fd17a', roughness: 0.08, metalness: 0, clearcoat: 1, emissive: 0.08 },
  obsidian: { label: 'Obsidian', color: '#1d1b22', roughness: 0.12, metalness: 0.3, clearcoat: 1, emissive: 0 },
  glow: { label: 'Glow', color: '#ffb347', roughness: 0.4, metalness: 0, clearcoat: 0, emissive: 1.4 },
};

export const PartMaterialSchema = z.object({
  preset: MaterialPresetSchema,
  color: z.string().regex(/^#[0-9a-fA-F]{6}$/),
  roughness: z.number().min(0).max(1),
  metalness: z.number().min(0).max(1),
});
export type PartMaterial = z.infer<typeof PartMaterialSchema>;

export function materialFromPreset(preset: MaterialPreset, color?: string): PartMaterial {
  const def = MATERIAL_PRESET_DEFS[preset];
  return { preset, color: color ?? def.color, roughness: def.roughness, metalness: def.metalness };
}

/* ------------------------------------------------------------------ */
/* Assets                                                              */
/* ------------------------------------------------------------------ */

/**
 * A socket is an attachment point on a part, expressed in the part's local
 * space (the same space the GLB is authored in). In Blender these are Empties
 * named `SOCKET_<name>` — see tools/blender/export_asset.py.
 */
export const SocketSchema = z.object({
  name: z.string().regex(/^[a-z0-9_]+$/),
  label: z.string().optional(),
  position: Vec3Schema,
  rotation: Vec3Schema.default([0, 0, 0]),
  accepts: z.array(PartCategorySchema).min(1),
  /** Name of the socket that mirrors this one across the X axis (e.g. arm_l ↔ arm_r). */
  mirror: z.string().optional(),
  /**
   * The rotation keeps +Y on the outward surface normal and the part's 'up' towards
   * the sky. Parts whose manifest says mount: 'front' are turned to face outwards.
   */
  upright: z.boolean().optional(),
});
export type SocketDef = z.infer<typeof SocketSchema>;

export const AssetSourceSchema = z.enum(['demo', 'blender', 'upload']);
export type AssetSource = z.infer<typeof AssetSourceSchema>;

/** The `asset.json` file that lives next to every model in asset storage. */
export const AssetManifestSchema = z.object({
  id: z.string().regex(/^[a-z0-9][a-z0-9_-]{1,63}$/, 'lowercase id: a-z, 0-9, - and _'),
  name: z.string().min(1).max(80),
  category: PartCategorySchema,
  description: z.string().max(500).default(''),
  tags: z.array(z.string()).default([]),
  version: z.string().default('1.0.0'),
  /** Model filename relative to the asset folder. GLB is the delivery format. */
  model: z.string().regex(/^[a-z0-9_-]+\.glb$/).default('model.glb'),
  preview: z.string().regex(/^[a-z0-9_-]+\.(png|jpg|webp)$/).optional(),
  /** Point in local space that sits on the parent socket. Usually [0,0,0]. */
  anchor: Vec3Schema.default([0, 0, 0]),
  sockets: z.array(SocketSchema).default([]),
  /** 'up': the base sits on the surface and the part grows along +Y. 'front': the part faces +Z. */
  mount: z.enum(['up', 'front']).default('up'),
  /** Socket names this part looks for first (e.g. a sword prefers 'hand'). */
  prefers: z.array(z.string()).default([]),
  defaultScale: z.number().positive().default(1),
  mirrorable: z.boolean().default(true),
  defaultMaterial: MaterialPresetSchema.default('flesh'),
  defaultColor: z
    .string()
    .regex(/^#[0-9a-fA-F]{6}$/)
    .optional(),
  stats: z
    .object({
      triangles: z.number().int().nonnegative(),
      vertices: z.number().int().nonnegative(),
      bounds: Vec3Schema,
    })
    .optional(),
  author: z.string().default('MonsterForge'),
  license: z.string().default('CC-BY-4.0'),
  source: AssetSourceSchema.default('upload'),
});
export type AssetManifest = z.infer<typeof AssetManifestSchema>;
export type AssetManifestInput = z.input<typeof AssetManifestSchema>;

/** What the API returns: the manifest plus resolved URLs. */
export interface AssetRecord extends AssetManifest {
  modelUrl: string;
  previewUrl: string | null;
  createdAt: string;
  updatedAt: string;
}

/* ------------------------------------------------------------------ */
/* Monster documents                                                   */
/* ------------------------------------------------------------------ */

export const TransformSchema = z.object({
  position: Vec3Schema,
  /** Euler XYZ, radians. */
  rotation: Vec3Schema,
  scale: Vec3Schema,
});
export type Transform = z.infer<typeof TransformSchema>;

export const PartInstanceSchema = z.object({
  uid: z.string().min(1).max(64),
  assetId: z.string().min(1).max(64),
  name: z.string().max(80),
  /** Parent part. Transform is local to the parent (or world when null). */
  parentUid: z.string().nullable().default(null),
  /** Socket on the parent this part is attached to. */
  socket: z.string().nullable().default(null),
  /**
   * When set, this instance is a live mirror of another part: it renders the
   * source (and its whole subtree) reflected across the parent's X axis, and
   * owns no transform/material of its own.
   */
  mirrorOf: z.string().nullable().default(null),
  transform: TransformSchema,
  material: PartMaterialSchema,
  visible: z.boolean().default(true),
});
export type PartInstance = z.infer<typeof PartInstanceSchema>;

export const PrintSettingsSchema = z.object({
  heightMm: z.number().min(10).max(500).default(75),
  base: z.boolean().default(true),
  baseDiameterMm: z.number().min(10).max(200).default(32),
});
export type PrintSettings = z.infer<typeof PrintSettingsSchema>;

export const MonsterDocumentSchema = z.object({
  schemaVersion: z.literal(1).default(1),
  parts: z.array(PartInstanceSchema).max(400),
  print: PrintSettingsSchema.prefault({}),
});
export type MonsterDocument = z.infer<typeof MonsterDocumentSchema>;

/* ------------------------------------------------------------------ */
/* Projects                                                            */
/* ------------------------------------------------------------------ */

export interface ProjectSharing {
  visibility: 'private' | 'public';
  remix: 'disabled' | 'allowed_with_attribution';
  inGallery: boolean;
  showAttribution: boolean;
  publishedAt: string | null;
}

export interface CreatorRef {
  username: string;
  displayName: string;
}

export interface ProjectSummary {
  id: string;
  name: string;
  description: string;
  thumbnailUrl: string | null;
  partCount: number;
  createdAt: string;
  updatedAt: string;
  sharing: ProjectSharing;
  /** True when the requester owns the project. */
  isOwner: boolean;
  /** Creator attribution (only when the creator allows it). */
  creator: CreatorRef | null;
  remixOf: { projectId: string; projectName: string; ownerName: string; kind: 'remix' | 'inspiration' } | null;
  /** Moderation state — only shown to the owner and staff. */
  moderation: { state: 'visible' | 'hidden' | 'removed'; reason: string | null } | null;
  /** What the requester may do (computed by the backend permission layer). */
  can: { edit: boolean; remix: boolean; inspire: boolean; report: boolean };
}

export interface Project extends ProjectSummary {
  document: MonsterDocument;
}

export const PublishSchema = z.object({
  /** Explicit confirmation that the user read what becomes public (spec §5). */
  confirm: z.literal(true),
  remix: z.enum(['disabled', 'allowed_with_attribution']).default('disabled'),
  inGallery: z.boolean().default(false),
  showAttribution: z.boolean().default(true),
});
export type PublishInput = z.input<typeof PublishSchema>;

export const ProjectWriteSchema = z.object({
  name: z.string().min(1).max(80),
  description: z.string().max(1000).default(''),
  document: MonsterDocumentSchema,
  /** PNG data URL captured from the viewport. */
  thumbnail: z
    .string()
    .startsWith('data:image/png;base64,')
    .max(4_000_000)
    .optional(),
});
export type ProjectWrite = z.input<typeof ProjectWriteSchema>;

/* ------------------------------------------------------------------ */
/* API envelopes                                                       */
/* ------------------------------------------------------------------ */

export interface ApiError {
  error: { code: string; message: string; details?: unknown };
}

export interface SystemInfo {
  name: 'MonsterForge';
  version: string;
  database: 'postgres' | 'file';
  storage: string;
  assetCount: number;
  projectCount: number;
}
