import { useEffect, type ButtonHTMLAttributes, type ReactNode } from 'react';
import { create } from 'zustand';
import {
  Bone,
  Bug,
  CircleDot,
  Crown,
  Ear,
  Fish,
  PawPrint,
  Footprints,
  Feather,
  Gem,
  Shield,
  Hand,
  Skull,
  Sparkles,
  Squirrel,
  Triangle,
  X,
  type LucideIcon,
} from 'lucide-react';
import type { PartCategory } from '@monsterforge/shared';

/* ------------------------------- brand -------------------------------- */

export function LogoMark({ size = 28 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 32 32" aria-hidden>
      <rect width="32" height="32" rx="7" fill="var(--panel-2)" stroke="var(--line-strong)" />
      <path
        d="M8 24V11l4-4 4 6 4-6 4 4v13l-4-3-4 3-4-3z"
        fill="none"
        stroke="var(--ember)"
        strokeWidth="2.2"
        strokeLinejoin="round"
      />
      <circle cx="13" cy="15" r="1.6" fill="var(--rune)" />
      <circle cx="19" cy="15" r="1.6" fill="var(--rune)" />
    </svg>
  );
}

export function Wordmark() {
  return (
    <span className="wordmark">
      <LogoMark />
      <span>
        Monster<b>Forge</b>
      </span>
    </span>
  );
}

/* ------------------------------ controls ------------------------------ */

type Variant = 'primary' | 'secondary' | 'ghost' | 'danger';

export function Button({
  variant = 'secondary',
  icon: Icon,
  children,
  className = '',
  busy,
  ...rest
}: ButtonHTMLAttributes<HTMLButtonElement> & { variant?: Variant; icon?: LucideIcon; busy?: boolean }) {
  return (
    <button className={`btn btn--${variant} ${className}`} disabled={busy || rest.disabled} {...rest}>
      {busy ? <Spinner small /> : Icon ? <Icon size={16} strokeWidth={2} /> : null}
      {children && <span>{children}</span>}
    </button>
  );
}

export function IconButton({
  icon: Icon,
  label,
  active,
  className = '',
  ...rest
}: ButtonHTMLAttributes<HTMLButtonElement> & { icon: LucideIcon; label: string; active?: boolean }) {
  return (
    <button
      className={`icon-btn${active ? ' is-active' : ''} ${className}`}
      aria-label={label}
      aria-pressed={active}
      title={label}
      {...rest}
    >
      <Icon size={17} strokeWidth={1.9} />
    </button>
  );
}

export function Spinner({ small }: { small?: boolean }) {
  return <span className={`spinner${small ? ' spinner--sm' : ''}`} role="status" aria-label="Loading" />;
}

export function EmptyState({
  icon: Icon,
  title,
  children,
  action,
}: {
  icon: LucideIcon;
  title: string;
  children?: ReactNode;
  action?: ReactNode;
}) {
  return (
    <div className="empty">
      <div className="empty__icon">
        <Icon size={26} strokeWidth={1.6} />
      </div>
      <h3>{title}</h3>
      {children && <p>{children}</p>}
      {action}
    </div>
  );
}

export function Modal({
  title,
  onClose,
  children,
  wide,
}: {
  title: string;
  onClose: () => void;
  children: ReactNode;
  wide?: boolean;
}) {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => e.key === 'Escape' && onClose();
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [onClose]);
  return (
    <div className="modal-backdrop" onMouseDown={(e) => e.target === e.currentTarget && onClose()}>
      <div className={`modal${wide ? ' modal--wide' : ''}`} role="dialog" aria-modal aria-label={title}>
        <header className="modal__head">
          <h2>{title}</h2>
          <IconButton icon={X} label="Close" onClick={onClose} />
        </header>
        <div className="modal__body">{children}</div>
      </div>
    </div>
  );
}

/* ------------------------------- toasts ------------------------------- */

interface Toast {
  id: number;
  kind: 'info' | 'success' | 'error';
  text: string;
}
const useToasts = create<{ toasts: Toast[]; push: (t: Omit<Toast, 'id'>) => void; drop: (id: number) => void }>(
  (set, get) => ({
    toasts: [],
    push: (t) => {
      const id = Date.now() + Math.random();
      set({ toasts: [...get().toasts.slice(-3), { ...t, id }] });
      setTimeout(() => get().drop(id), t.kind === 'error' ? 6000 : 3200);
    },
    drop: (id) => set({ toasts: get().toasts.filter((x) => x.id !== id) }),
  }),
);

export const toast = {
  info: (text: string) => useToasts.getState().push({ kind: 'info', text }),
  success: (text: string) => useToasts.getState().push({ kind: 'success', text }),
  error: (text: string) => useToasts.getState().push({ kind: 'error', text }),
};

export function Toaster() {
  const toasts = useToasts((s) => s.toasts);
  return (
    <div className="toaster" aria-live="polite">
      {toasts.map((t) => (
        <div key={t.id} className={`toast toast--${t.kind}`} onClick={() => useToasts.getState().drop(t.id)}>
          {t.text}
        </div>
      ))}
    </div>
  );
}

/* ---------------------------- category icons -------------------------- */

export const CATEGORY_ICONS: Record<PartCategory, LucideIcon> = {
  body: Squirrel,
  head: Skull,
  eyes: CircleDot,
  mouth: Bug,
  horns: Triangle,
  ears: Ear,
  nose: PawPrint,
  fins: Fish,
  arms: Hand,
  legs: Footprints,
  wings: Feather,
  tail: Sparkles,
  spikes: Bone,
  special: Gem,
  armor: Shield,
  accessories: Crown,
};

export function timeAgo(iso: string) {
  const s = (Date.now() - new Date(iso).getTime()) / 1000;
  if (s < 60) return 'just now';
  if (s < 3600) return `${Math.floor(s / 60)} min ago`;
  if (s < 86400) return `${Math.floor(s / 3600)} h ago`;
  if (s < 86400 * 30) return `${Math.floor(s / 86400)} d ago`;
  return new Date(iso).toLocaleDateString();
}
