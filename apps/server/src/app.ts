import fs from 'node:fs';
import path from 'node:path';
import express from 'express';
import type { SystemInfo } from '@monsterforge/shared';
import { config } from './config.js';
import type { AppContext } from './context.js';
import { errorHandler, route } from './http.js';
import { assetRoutes } from './routes/assets.js';
import { projectRoutes } from './routes/projects.js';
import { authRoutes } from './auth/routes.js';
import { authenticate, csrf, localHostOnly, rateLimit, sameOriginOnly, securityHeaders } from './auth/middleware.js';
import { privacyModule } from './privacy/index.js';

export function createApp(ctx: AppContext, opts: { serveWeb?: boolean } = {}) {
  const app = express();
  app.disable('x-powered-by');
  // Behind a reverse proxy / PaaS load balancer the client IP comes from X-Forwarded-For.
  if (config.production) app.set('trust proxy', 1);
  if (config.desktop) app.use(localHostOnly, sameOriginOnly);
  app.use(securityHeaders(config.production));
  // Before the body parser, so a flood of large requests is turned away unread.
  app.use('/api', rateLimit({ windowMs: 60_000, max: 600 }));
  app.use(express.json({ limit: '8mb' }));
  app.use(authenticate(ctx.accounts, ctx.cookies));
  app.use('/api', csrf(ctx.cookies));

  app.get(
    '/api/system',
    route(async (_req, res) => {
      const info: SystemInfo = {
        name: 'MonsterForge',
        version: config.version,
        database: ctx.repo.kind,
        storage: ctx.storage.kind,
        assetCount: (await ctx.repo.assets.ids()).length,
        projectCount: await ctx.repo.projects.count(),
      };
      res.json(info);
    }),
  );
  app.use('/api', authRoutes(ctx));
  app.use('/api', assetRoutes(ctx));
  app.use('/api', projectRoutes(ctx));
  app.use('/api', privacyModule(ctx));
  app.use('/api', (_req, res) => {
    res.status(404).json({ error: { code: 'not_found', message: 'No such endpoint' } });
  });

  // Only the public parts library is served statically. Project thumbnails and
  // avatars go through permission-checked API routes.
  app.use('/files/assets', express.static(config.assetsDir, { index: false, dotfiles: 'deny', maxAge: '1h' }));

  if (opts.serveWeb !== false && fs.existsSync(config.webDist)) {
    app.use(express.static(config.webDist));
    app.get(/^\/(?!api|files).*/, (_req, res) => res.sendFile(path.join(config.webDist, 'index.html')));
  }

  app.use(errorHandler);
  return app;
}
