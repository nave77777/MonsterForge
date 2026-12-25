import fs from 'node:fs/promises';
import path from 'node:path';
import { newId } from './crypto.js';

export interface Mail {
  to: string;
  subject: string;
  text: string;
}

export interface Mailer {
  readonly kind: string;
  send(mail: Mail): Promise<void>;
}

/**
 * Development mailer: writes each message to storage/outbox/*.json instead of
 * sending it. A production deployment MUST provide a real transactional email
 * provider implementing `Mailer` (not included — see docs/SECURITY.md).
 */
export class OutboxMailer implements Mailer {
  readonly kind = 'outbox';
  readonly sent: (Mail & { at: string })[] = [];

  constructor(private readonly dir: string | null) {}

  async send(mail: Mail) {
    const entry = { ...mail, at: new Date().toISOString() };
    this.sent.push(entry);
    if (this.dir) {
      await fs.mkdir(this.dir, { recursive: true });
      await fs.writeFile(path.join(this.dir, `${Date.now()}-${newId()}.json`), JSON.stringify(entry, null, 2));
    }
  }
}
