/**
 * Storage abstraction. All files (asset models, previews, project thumbnails)
 * are addressed by a forward-slash key such as `assets/head/ogre_head/model.glb`.
 *
 * LocalStorage is the default. A cloud implementation (S3, R2, GCS) only needs
 * to implement this interface and return CDN/signed URLs from `publicUrl`.
 */
export interface StorageProvider {
  readonly kind: string;
  put(key: string, data: Buffer): Promise<void>;
  get(key: string): Promise<Buffer | null>;
  exists(key: string): Promise<boolean>;
  delete(key: string): Promise<void>;
  /** Delete every key under a prefix (a "folder"). */
  deletePrefix(prefix: string): Promise<void>;
  /** List keys under a prefix, recursively. */
  list(prefix: string): Promise<string[]>;
  publicUrl(key: string): string;
}

export function assertSafeKey(key: string): string {
  const normalized = key.replace(/\\/g, '/');
  if (
    normalized.startsWith('/') ||
    normalized.split('/').some((seg) => seg === '..' || seg === '') ||
    /[:*?"<>|]/.test(normalized)
  ) {
    throw new Error(`Unsafe storage key: ${key}`);
  }
  return normalized;
}
