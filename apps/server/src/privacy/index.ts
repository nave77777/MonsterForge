/**
 * MonsterForge Privacy & Legal Center — server module entry point.
 *
 * Mounted under /api by app.ts. It depends only on the shared AppContext
 * (store, repo, storage, account service) and can be maintained independently
 * of the editor and asset library.
 */
import { Router } from 'express';
import type { AppContext } from '../context.js';
import { accountRoutes } from './api/account.js';
import { communityRoutes } from './api/community.js';
import { reportRoutes } from './api/reports.js';
import { legalRoutes } from './api/legal.js';
import { adminRoutes } from './api/admin.js';

export function privacyModule(ctx: AppContext) {
  const r = Router();
  r.use(accountRoutes(ctx));
  r.use(communityRoutes(ctx));
  r.use(reportRoutes(ctx));
  r.use(legalRoutes(ctx));
  r.use(adminRoutes(ctx));
  return r;
}
