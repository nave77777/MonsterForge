import type { Role } from '../../auth/types.js';

/**
 * Role-based access control (least privilege). Moderators handle content;
 * only admins touch personal-data requests, legal documents, incidents,
 * consent records, assets and the audit log.
 */
export const PERMISSIONS = {
  'reports.review': ['moderator', 'admin'],
  'moderation.act': ['moderator', 'admin'],
  'appeals.decide': ['moderator', 'admin'],
  'users.restrict': ['moderator', 'admin'],
  'legal.edit': ['admin'],
  'privacy.requests.view': ['admin'],
  'consent.view': ['admin'],
  'incidents.manage': ['admin'],
  'audit.view': ['admin'],
  'assets.manage': ['admin'],
  'roles.manage': ['admin'],
} as const satisfies Record<string, readonly Role[]>;

export type Permission = keyof typeof PERMISSIONS;

export function can(role: Role | undefined | null, permission: Permission): boolean {
  return !!role && (PERMISSIONS[permission] as readonly Role[]).includes(role);
}

export function permissionsFor(role: Role): Permission[] {
  return (Object.keys(PERMISSIONS) as Permission[]).filter((p) => can(role, p));
}
