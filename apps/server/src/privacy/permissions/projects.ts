/**
 * Content permissions for monster projects — the single source of truth used by
 * every project, community and moderation endpoint (spec §2, §5, §8).
 */
import type { ProjectRow } from '../../repo/Repository.js';
import type { UserRecord } from '../../auth/types.js';
import { can } from './roles.js';

type Viewer = UserRecord | null | undefined;

const isStaff = (v: Viewer) => can(v?.role, 'reports.review');

/** Visible to people other than the owner (public audience). */
export function isPubliclyVisible(p: ProjectRow, owner: UserRecord | null): boolean {
  if (!owner || owner.status === 'deleted') return false;
  if (p.visibility !== 'public') return false;
  if (!owner.privacy.allowOthersToViewCreations) return false;
  if (p.moderation && p.moderation.state !== 'visible') return false;
  return true;
}

export function canView(viewer: Viewer, p: ProjectRow, owner: UserRecord | null): boolean {
  // Owners always see their own work (even when moderated, so they can appeal).
  if (viewer && p.ownerId && viewer.id === p.ownerId) return true;
  if (isStaff(viewer)) return true; // moderation needs access; access is audit-logged by callers
  return isPubliclyVisible(p, owner);
}

export function canEdit(viewer: Viewer, p: ProjectRow): boolean {
  return !!viewer && !!p.ownerId && viewer.id === p.ownerId;
}

export function canRemix(viewer: Viewer, p: ProjectRow, owner: UserRecord | null): boolean {
  if (!viewer || viewer.id === p.ownerId) return false;
  return isPubliclyVisible(p, owner) && p.remix === 'allowed_with_attribution' && !!owner?.privacy.allowRemix;
}

export function canUseAsInspiration(viewer: Viewer, p: ProjectRow, owner: UserRecord | null): boolean {
  if (!viewer || viewer.id === p.ownerId) return false;
  return isPubliclyVisible(p, owner) && !!owner?.privacy.allowInspiration;
}

export function inCommunityGallery(p: ProjectRow, owner: UserRecord | null): boolean {
  return isPubliclyVisible(p, owner) && p.inGallery && !!owner?.privacy.showInCommunitySearch;
}

export function canViewProfile(viewer: Viewer, u: UserRecord): boolean {
  if (u.status === 'deleted') return false;
  if (viewer && viewer.id === u.id) return true;
  if (isStaff(viewer)) return true;
  return u.privacy.profileVisibility === 'public';
}
