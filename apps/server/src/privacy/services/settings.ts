import { z } from 'zod';
import type { Store } from '../../store/Store.js';
import type { StorageProvider } from '../../storage/StorageProvider.js';
import type { Repository } from '../../repo/Repository.js';
import type { UserRecord } from '../../auth/types.js';
import type { AccountService, ClientInfo } from '../../auth/service.js';
import { HttpError } from '../../http.js';

export const PrivacySettingsPatch = z
  .object({
    profileVisibility: z.enum(['private', 'public']),
    showInCreatorListings: z.boolean(),
    defaultCreationVisibility: z.enum(['private', 'public']),
    allowOthersToViewCreations: z.boolean(),
    allowRemix: z.boolean(),
    allowInspiration: z.boolean(),
    showInCommunitySearch: z.boolean(),
    securityNotifications: z.boolean(),
  })
  .partial()
  .strict();

export const ProfilePatch = z
  .object({
    displayName: z.string().trim().min(1).max(40),
    username: z.string().regex(/^[a-z0-9_]{3,24}$/, '3–24 characters: a–z, 0–9 and _'),
  })
  .partial()
  .strict();

const AVATAR_TYPES: { magic: number[]; ext: string }[] = [
  { magic: [0x89, 0x50, 0x4e, 0x47], ext: 'png' },
  { magic: [0xff, 0xd8, 0xff], ext: 'jpg' },
  { magic: [0x52, 0x49, 0x46, 0x46], ext: 'webp' },
];

/**
 * Privacy & profile settings. Changing a setting updates the stored record that
 * the permission layer (permissions/projects.ts) reads on every request, so the
 * effect is enforced by the backend immediately.
 */
export class SettingsService {
  constructor(
    private readonly store: Store,
    private readonly repo: Repository,
    private readonly storage: StorageProvider,
    private readonly accounts: AccountService,
  ) {}

  private users = () => this.store.collection<UserRecord>('users');

  async updatePrivacy(u: UserRecord, patch: z.infer<typeof PrivacySettingsPatch>, client: ClientInfo) {
    const next = { ...u.privacy, ...patch };
    // A listing in public creator directories only makes sense for a public profile.
    if (next.profileVisibility === 'private') next.showInCreatorListings = false;
    await this.users().update(u.id, { privacy: next, updatedAt: new Date().toISOString() });
    // Turning off viewing removes all creations from public view at once (no per-project edits needed).
    const changed = Object.keys(patch).filter((k) => (u.privacy as unknown as Record<string, unknown>)[k] !== (patch as Record<string, unknown>)[k]);
    if (changed.length) await this.accounts.event(u.id, 'privacy_changed', client, changed.join(', '));
    return next;
  }

  async updateProfile(u: UserRecord, patch: z.infer<typeof ProfilePatch>) {
    if (patch.username && patch.username !== u.username) {
      const taken = await this.users().findOne({ username: patch.username });
      if (taken) throw new HttpError(409, 'username_taken', 'That username is taken.');
    }
    return this.users().update(u.id, { ...patch, updatedAt: new Date().toISOString() });
  }

  async setAvatar(u: UserRecord, data: Buffer) {
    if (data.length > 1_000_000) throw new HttpError(413, 'too_large', 'Profile pictures must be under 1 MB.');
    const type = AVATAR_TYPES.find((t) => t.magic.every((b, i) => data[i] === b));
    if (!type) throw new HttpError(400, 'invalid_image', 'Use a PNG, JPEG or WebP image.');
    if (u.avatarKey) await this.storage.delete(u.avatarKey);
    const key = `users/${u.id}/avatar.${type.ext}`;
    await this.storage.put(key, data);
    await this.users().update(u.id, { avatarKey: key, updatedAt: new Date().toISOString() });
  }

  async removeAvatar(u: UserRecord) {
    if (u.avatarKey) await this.storage.delete(u.avatarKey);
    await this.users().update(u.id, { avatarKey: null });
  }

  /** Plain-language summary of what MonsterForge stores about this user (privacy dashboard). */
  async dataSummary(u: UserRecord) {
    const projects = await this.repo.projects.query({ ownerId: u.id });
    const sessions = await this.accounts.listSessions(u.id);
    const events = await this.accounts.events().find({ userId: u.id });
    return [
      { category: 'Account', items: [`Email: ${u.email}`, `Username: ${u.username}`, `Display name: ${u.displayName}`, `Created: ${u.createdAt}`, `Profile picture: ${u.avatarKey ? 'yes' : 'none'}`], why: 'To run your account and sign you in.' },
      { category: 'Age check', items: [u.ageGate ? `Passed for ${u.ageGate.jurisdiction} (rule ${u.ageGate.ruleVersion})` : 'Not recorded'], why: 'To meet minimum-age rules. Your birth date is not stored.' },
      { category: 'Monster projects', items: [`${projects.length} saved projects`, `${projects.filter((p) => p.visibility === 'public').length} published`], why: 'To save and show your creations according to your settings.' },
      { category: 'Sessions', items: [`${sessions.length} active sessions (approximate network location and browser only)`], why: 'To keep you signed in and let you sign out other devices.' },
      { category: 'Security log', items: [`${events.length} security events`], why: 'To protect your account and show you recent activity.' },
      { category: 'Privacy & consent', items: ['Your privacy settings', 'Your cookie choices and the policy version'], why: 'To honour your choices and prove we did.' },
    ];
  }
}
