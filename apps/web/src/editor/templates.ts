import {
  materialFromPreset,
  type AssetRecord,
  type MaterialPreset,
  type MonsterDocument,
  type PartInstance,
  type Vec3,
} from '@monsterforge/shared';
import { findNamedSocket, placePart } from './assemble';

interface PartOptions {
  color?: string;
  material?: MaterialPreset;
  scale?: number;
  /** Place one part only, without its left/right twin. */
  single?: boolean;
  /** Fixed rotation relative to the parent part, in radians, instead of the socket direction. */
  rotation?: Vec3;
}

export interface Template {
  id: string;
  name: string;
  blurb: string;
  recipe: (string | [string, PartOptions])[];
}

const MOSS = '#5e5a44';
const RUST = '#a8623a';
const PLUM = '#8a6a86';
const BRINE = '#4f7a72';

/**
 * Starter creatures assembled from the asset catalog. Entries are `assetId` or
 * `assetId@socket` to pin a socket, optionally with colour, material and size.
 * Missing ids are skipped, so templates keep working if the catalog changes.
 */
export const TEMPLATES: Template[] = [
  // First entry is the featured specimen on the home page.
  {
    id: 'elder_dragon',
    name: 'Elder Dragon',
    blurb: 'Great-winged dragon with swept horns, slit eyes and a burning sail.',
    recipe: [
      'mf_body_001',
      'mf_head_001',
      ['mf_eyes_001@eye_l', { scale: 0.85 }],
      ['mf_horn_005@horn_l', { scale: 0.7, color: '#c9b48c' }],
      'mf_leg_001',
      'mf_leg_001',
      'mf_wing_001',
      'mf_tail_001',
      ['mf_fin_003@spine', { scale: 0.9, color: '#5d3a26' }],
    ],
  },
  {
    id: 'grovekeeper',
    name: 'Grovekeeper',
    blurb: 'Mossy forest giant with branch arms and a bonsai growing from its back.',
    recipe: [
      ['mf_body_018', { color: MOSS }],
      ['mf_head_015', { color: '#6a5038' }],
      ['mf_eyes_039@eye_l', { scale: 0.7 }],
      ['mf_ear_013@ear_l', { scale: 0.8 }],
      'mf_arm_021',
      ['mf_leg_018', { color: MOSS }],
      ['mf_special_042@spine', { scale: 1.5 }],
      ['mf_special_050@crown', { scale: 0.7 }],
    ],
  },
  {
    id: 'scrap_sentinel',
    name: 'Scrap Sentinel',
    blurb: 'Rolling war machine with cannon arms, jet thrusters and camera eyes.',
    recipe: [
      ['mf_body_021', { color: RUST }],
      ['mf_head_033', { color: RUST }],
      ['mf_eyes_029@eye_l', { scale: 0.75 }],
      ['mf_ear_011@ear_l', { scale: 0.8 }],
      ['mf_horn_016@crown', { scale: 0.8, single: true }],
      'mf_arm_022',
      'mf_leg_030',
      ['mf_special_048@spine', { scale: 1.2 }],
    ],
  },
  {
    id: 'hive_stalker',
    name: 'Hive Stalker',
    blurb: 'Insect hunter with compound eyes, scything arms and a wasp nest on its back.',
    recipe: [
      'mf_body_008',
      'mf_head_020',
      ['mf_eyes_013@eye_l', { scale: 0.9 }],
      'mf_arm_015',
      'mf_leg_011',
      'mf_leg_011',
      'mf_wing_008',
      'mf_tail_016',
      ['mf_special_038@spine', { scale: 0.9 }],
    ],
  },
  {
    id: 'cottage_hare',
    name: 'Cottage Hare',
    blurb: 'Gentle wanderer with star eyes, rabbit ears and a tiny house on its back.',
    recipe: [
      ['mf_body_004', { color: PLUM }],
      ['mf_head_006', { color: PLUM }],
      ['mf_eyes_035@eye_l', { scale: 0.85, color: PLUM }],
      ['mf_ear_004@ear_l', { color: PLUM }],
      ['mf_leg_005', { color: PLUM }],
      ['mf_leg_005', { color: PLUM }],
      ['mf_tail_024', { scale: 0.7, color: '#a884a2' }],
      ['mf_special_054@spine', { scale: 1.4 }],
    ],
  },
  {
    id: 'ember_fiend',
    name: 'Ember Fiend',
    blurb: 'Hulking demon with burning eyes, four clawed arms and membrane wings.',
    recipe: [
      'mf_body_017',
      'mf_head_030',
      ['mf_eyes_033@eye_l', { scale: 0.6 }],
      'mf_arm_003',
      'mf_arm_003',
      'mf_leg_023',
      'mf_wing_012',
      'mf_tail_007',
      ['mf_special_043@chest', { scale: 1.1 }],
    ],
  },
  {
    id: 'captain_brine',
    name: 'Captain Brine',
    blurb: "Reef-grown sailor with a shark's grin, a hook, a peg leg and coral horns.",
    recipe: [
      ['mf_body_020', { color: BRINE }],
      ['mf_head_029', { color: BRINE }],
      ['mf_eyes_021@eye_l', { scale: 0.6, single: true, color: BRINE }],
      ['mf_eyes_024@eye_r', { scale: 0.75, single: true, color: BRINE }],
      ['mf_mouth_004@mouth', { scale: 0.7, color: BRINE }],
      ['mf_horn_010@horn_l', { scale: 0.7 }],
      ['mf_arm_005@arm_l', { single: true, color: BRINE }],
      ['mf_arm_023@arm_r', { single: true, color: BRINE }],
      ['mf_leg_019@leg_l', { single: true, color: BRINE }],
      ['mf_leg_028@leg_r', { single: true, color: BRINE }],
      ['mf_accessory_031@hand', { single: true, rotation: [0, 0, 0] }],
      ['mf_special_039@spine', { scale: 1.5, single: true }],
    ],
  },
  {
    id: 'grave_warden',
    name: 'Grave Warden',
    blurb: 'Candle-lit skeleton with ember eyes, tattered wings and a scythe.',
    recipe: [
      'mf_body_019',
      'mf_head_027',
      ['mf_eyes_025@eye_l', { scale: 0.7 }],
      ['mf_horn_009@horn_l', { scale: 0.7 }],
      ['mf_arm_004@arm_l', { single: true }],
      ['mf_arm_004@arm_r', { single: true }],
      'mf_leg_020',
      'mf_wing_004',
      ['mf_accessory_032@hand', { single: true, rotation: [0.12, 0, 0] }],
      ['mf_special_041@spine', { scale: 1.2 }],
      'mf_tail_019',
    ],
  },
];

export function assembleTemplate(t: Template, catalog: Record<string, AssetRecord>): MonsterDocument {
  let parts: PartInstance[] = [];
  for (const entry of t.recipe) {
    const [spec, o]: [string, PartOptions] = typeof entry === 'string' ? [entry, {}] : entry;
    const [id, socketName] = spec.split('@');
    const asset = catalog[id];
    if (!asset) continue;
    const target = socketName ? findNamedSocket(parts, catalog, socketName) : null;
    const { added } = placePart(parts, catalog, asset, { mirror: !o.single, target });
    for (const p of added) {
      const k = o.scale ?? 1;
      p.transform = { ...p.transform, rotation: o.rotation ?? p.transform.rotation, scale: p.transform.scale.map((v) => v * k) as Vec3 };
      if (o.color || o.material) p.material = materialFromPreset(o.material ?? asset.defaultMaterial, o.color ?? asset.defaultColor);
    }
    parts = [...parts, ...added];
  }
  return { schemaVersion: 1, parts, print: { heightMm: 75, base: true, baseDiameterMm: 32 } };
}
