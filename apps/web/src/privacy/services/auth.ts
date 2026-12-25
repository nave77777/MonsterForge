import { create } from 'zustand';
import { authApi, type Me } from './api';

interface AuthState {
  status: 'loading' | 'ready';
  user: Me | null;
  permissions: string[];
  mfaPending: boolean;
  /** 'desktop' inside the installed app: local profile, no community, no accounts. */
  edition: 'web' | 'desktop';
  refresh: () => Promise<void>;
  set: (r: { user: Me | null; permissions?: string[]; mfaPending?: boolean }) => void;
  logout: () => Promise<void>;
  can: (p: string) => boolean;
}

/** Signed-in user (from the server session cookie; nothing secret is kept client-side). */
export const useAuth = create<AuthState>((set, get) => ({
  status: 'loading',
  user: null,
  permissions: [],
  mfaPending: false,
  edition: 'web',
  refresh: async () => {
    try {
      const r = await authApi.me();
      set({ status: 'ready', user: r.user, permissions: r.permissions ?? [], mfaPending: r.mfaPending, edition: r.edition ?? 'web' });
    } catch {
      set({ status: 'ready', user: null, permissions: [], mfaPending: false });
    }
  },
  set: (r) => set({ status: 'ready', user: r.user, permissions: r.permissions ?? [], mfaPending: !!r.mfaPending }),
  logout: async () => {
    await authApi.logout().catch(() => undefined);
    set({ user: null, permissions: [], mfaPending: false });
  },
  can: (p) => get().permissions.includes(p),
}));
