import { describe, it } from 'node:test';
import assert from 'node:assert/strict';
import { ConsentManager, CONSENT_KEY } from '../consent/consent';

const mem = () => {
  const m = new Map<string, string>();
  return { getItem: (k: string) => m.get(k) ?? null, setItem: (k: string, v: string) => void m.set(k, v), m };
};
let n = 0;
const id = () => `anon-${++n}`;

describe('consent manager', () => {
  it('blocks optional technologies before consent', () => {
    const cm = new ConsentManager(mem(), 'v1', id);
    let loaded = false;
    cm.register('analytics', 'test-analytics', () => (loaded = true));
    assert.equal(loaded, false);
    assert.equal(cm.needsDecision(), true);
    assert.deepEqual(cm.choices(), { analytics: false, functional: false, marketing: false });
  });

  it('loads only the consented category, at the moment consent is given', () => {
    const cm = new ConsentManager(mem(), 'v1', id);
    const log: string[] = [];
    cm.register('analytics', 'a', () => log.push('a'));
    cm.register('marketing', 'm', () => log.push('m'));
    cm.decide({ analytics: true, functional: false, marketing: false });
    assert.deepEqual(log, ['a']);
    assert.deepEqual(cm.loaded(), ['a']);
  });

  it('rejecting keeps everything off and is remembered', () => {
    const s = mem();
    const cm = new ConsentManager(s, 'v1', id);
    cm.decide({ analytics: false, functional: false, marketing: false });
    const again = new ConsentManager(s, 'v1', id);
    let loaded = false;
    again.register('analytics', 'a', () => (loaded = true));
    assert.equal(loaded, false);
    assert.equal(again.needsDecision(), false);
  });

  it('a new policy version re-prompts and does not reuse old consent', () => {
    const s = mem();
    new ConsentManager(s, 'v1', id).decide({ analytics: true, functional: true, marketing: true });
    const v2 = new ConsentManager(s, 'v2', id);
    let loaded = false;
    v2.register('analytics', 'a', () => (loaded = true));
    assert.equal(v2.needsDecision(), true);
    assert.equal(loaded, false);
  });

  it('records the policy version and keeps a stable anonymous id', () => {
    const s = mem();
    const cm = new ConsentManager(s, 'v1', id);
    const first = cm.decide({ analytics: false, functional: true, marketing: false });
    const second = cm.decide({ analytics: false, functional: false, marketing: false });
    assert.equal(first.anonymousId, second.anonymousId);
    assert.equal(JSON.parse(s.m.get(CONSENT_KEY)!).policyVersion, 'v1');
  });
});
