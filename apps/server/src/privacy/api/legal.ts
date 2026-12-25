import { Router } from 'express';
import type { AppContext } from '../../context.js';
import { route } from '../../http.js';

/** Public Legal Center (spec §10): current version, effective date and full history. */
export function legalRoutes(ctx: AppContext) {
  const r = Router();
  r.get('/legal', route(async (_req, res) => res.json(await ctx.legal.index())));
  r.get('/legal/:slug', route(async (req, res) => res.json(await ctx.legal.current(req.params.slug))));
  r.get('/legal/:slug/versions', route(async (req, res) => res.json(await ctx.legal.history(req.params.slug))));
  r.get('/legal/:slug/versions/:id', route(async (req, res) => res.json(await ctx.legal.version(req.params.slug, req.params.id))));
  return r;
}
