import path from 'node:path';
import { config } from './config.js';
import { LocalStorage } from './storage/LocalStorage.js';
import type { StorageProvider } from './storage/StorageProvider.js';
import type { Repository } from './repo/Repository.js';
import { FileRepository } from './repo/FileRepository.js';
import type { Store } from './store/Store.js';
import { FileStore } from './store/FileStore.js';
import { setEncryptionKey } from './auth/crypto.js';
import { OutboxMailer, type Mailer } from './auth/mailer.js';
import { AccountService } from './auth/service.js';
import type { CookieNames } from './auth/middleware.js';
import { AuditService } from './privacy/services/audit.js';
import { ConsentService } from './privacy/services/consent.js';
import { SettingsService } from './privacy/services/settings.js';
import { AccountDataService } from './privacy/services/account-data.js';
import { ModerationService } from './privacy/services/moderation.js';
import { LegalService } from './privacy/services/legal.js';
import { IncidentService } from './privacy/services/incidents.js';

export interface AppContext {
  repo: Repository;
  storage: StorageProvider;
  store: Store;
  mailer: Mailer;
  cookies: CookieNames;
  accounts: AccountService;
  audit: AuditService;
  consent: ConsentService;
  settings: SettingsService;
  accountData: AccountDataService;
  moderation: ModerationService;
  legal: LegalService;
  incidents: IncidentService;
}

export interface ContextOptions {
  /** Keep the database in memory (tests). Files still go to storageDir. */
  memory?: boolean;
  storageDir?: string;
  secretKey?: string;
  mailer?: Mailer;
}

export async function createContext(opts: ContextOptions = {}): Promise<AppContext> {
  const storageDir = opts.storageDir ?? config.storageDir;
  setEncryptionKey(opts.secretKey ?? config.secretKey());
  // Tests pass their own storageDir and keep assets inside it.
  const assetsDir = opts.storageDir ? null : config.assetsDir;
  const storage = new LocalStorage(storageDir, '/files', assetsDir);

  let repo: Repository;
  let store: Store;
  if (config.databaseUrl && !opts.memory) {
    // Loaded lazily so file-backed dev mode never needs a generated Prisma client.
    const { PrismaRepository } = await import('./repo/PrismaRepository.js');
    const { PrismaStore } = await import('./store/PrismaStore.js');
    repo = await new PrismaRepository().connect();
    store = await new PrismaStore().connect();
  } else {
    repo = await FileRepository.open(opts.memory ? null : path.join(storageDir, 'db.json'));
    store = await FileStore.open(opts.memory ? null : path.join(storageDir, 'store.json'));
  }

  const mailer = opts.mailer ?? new OutboxMailer(opts.memory ? null : path.join(storageDir, 'outbox'));
  const accounts = new AccountService(store, mailer, {
    sessionAbsoluteMs: config.session.absoluteMs,
    sessionIdleMs: config.session.idleMs,
    publicUrl: config.publicUrl,
  });
  const audit = new AuditService(store);
  const legal = new LegalService(store, audit);
  await legal.seed();

  return {
    repo,
    storage,
    store,
    mailer,
    cookies: { session: config.session.cookie, csrf: config.csrfCookie, secure: config.production },
    accounts,
    audit,
    consent: new ConsentService(store),
    settings: new SettingsService(store, repo, storage, accounts),
    accountData: new AccountDataService(store, repo, storage, accounts),
    moderation: new ModerationService(store, repo, audit),
    legal,
    incidents: new IncidentService(store, audit),
  };
}
