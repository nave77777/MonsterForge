import { create } from 'zustand';
import { PART_CATEGORIES, type AssetRecord } from '@monsterforge/shared';
import { api } from '../api/client';

interface CatalogState {
  status: 'idle' | 'loading' | 'ready' | 'error';
  error: string | null;
  assets: AssetRecord[];
  byId: Record<string, AssetRecord>;
  load: (force?: boolean) => Promise<void>;
  replace: (asset: AssetRecord) => void;
  remove: (id: string) => void;
}

const index = (assets: AssetRecord[]) => Object.fromEntries(assets.map((a) => [a.id, a]));

/** Client-side cache of the part catalog (all assets). */
export const useCatalog = create<CatalogState>((set, get) => ({
  status: 'idle',
  error: null,
  assets: [],
  byId: {},
  load: async (force = false) => {
    if (!force && (get().status === 'loading' || get().status === 'ready')) return;
    set({ status: 'loading', error: null });
    try {
      // Shelf order follows the build order of a creature: body first, extras last.
      const assets = (await api.assets()).sort(
        (a, b) =>
          PART_CATEGORIES.indexOf(a.category) - PART_CATEGORIES.indexOf(b.category) || a.name.localeCompare(b.name),
      );
      set({ assets, byId: index(assets), status: 'ready' });
    } catch (err) {
      set({ status: 'error', error: err instanceof Error ? err.message : 'Failed to load parts' });
    }
  },
  replace: (asset) => {
    const assets = get().assets.some((a) => a.id === asset.id)
      ? get().assets.map((a) => (a.id === asset.id ? asset : a))
      : [...get().assets, asset];
    set({ assets, byId: index(assets) });
  },
  remove: (id) => {
    const assets = get().assets.filter((a) => a.id !== id);
    set({ assets, byId: index(assets) });
  },
}));
