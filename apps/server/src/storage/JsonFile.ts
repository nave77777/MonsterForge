import fs from 'node:fs/promises';
import path from 'node:path';

/** Windows returns these when an antivirus, indexer or backup holds the file for a moment. */
const BUSY = new Set(['EPERM', 'EACCES', 'EBUSY']);
const RETRY_MS = [20, 50, 100, 250, 500, 1000, 1500];

type Io = Pick<typeof fs, 'mkdir' | 'writeFile' | 'rename'>;

/**
 * Saves one JSON file atomically (temp file + rename), one write at a time.
 * - save() resolves once a write that started after the call is on disk, so
 *   callers that arrive during a write share the next one.
 * - A busy file is retried. If a write still fails, only its own callers get the
 *   error: the next save() writes everything again.
 */
export class JsonFile {
  private running: Promise<void> | null = null;
  private next: Promise<void> | null = null;
  private unsaved = false;

  constructor(
    private readonly file: string,
    private readonly snapshot: () => string,
    private readonly io: Io = fs,
    private readonly retryMs: number[] = RETRY_MS,
  ) {}

  save(): Promise<void> {
    this.unsaved = true;
    // A queued write has not read the data yet, so it covers this call too.
    if (this.next) return this.next;
    if (!this.running) return (this.running = this.write());
    this.next = this.running
      .catch(() => {})
      .then(() => {
        this.next = null;
        return (this.running = this.write());
      });
    return this.next;
  }

  /** Waits for pending writes, and tries once more if the last one failed. */
  async close() {
    while (this.next || this.running) await (this.next ?? this.running)!.catch(() => {});
    if (this.unsaved) await this.save();
  }

  private async write() {
    try {
      await this.io.mkdir(path.dirname(this.file), { recursive: true });
      const tmp = `${this.file}.tmp`;
      this.unsaved = false;
      const text = this.snapshot();
      await this.retry(() => this.io.writeFile(tmp, text));
      await this.retry(() => this.io.rename(tmp, this.file));
    } catch (err) {
      this.unsaved = true;
      throw err;
    } finally {
      this.running = null;
    }
  }

  private async retry(step: () => Promise<unknown>) {
    for (let i = 0; ; i++) {
      try {
        await step();
        return;
      } catch (err) {
        if (i >= this.retryMs.length || !BUSY.has((err as NodeJS.ErrnoException).code ?? '')) throw err;
        await new Promise((r) => setTimeout(r, this.retryMs[i]));
      }
    }
  }
}
