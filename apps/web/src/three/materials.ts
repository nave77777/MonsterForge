import * as THREE from 'three';
import { MATERIAL_PRESET_DEFS, type PartMaterial } from '@monsterforge/shared';

export const SELECT_COLOR = '#45d6dc';

/** Build the physical material for a part. Presets add clearcoat/sheen/emission on top of colour. */
export function makePartMaterial(m: PartMaterial, highlight = false, painted = false): THREE.MeshPhysicalMaterial {
  const def = MATERIAL_PRESET_DEFS[m.preset];
  const mat = new THREE.MeshPhysicalMaterial({
    color: new THREE.Color(m.color),
    roughness: m.roughness,
    metalness: m.metalness,
    clearcoat: def.clearcoat,
    clearcoatRoughness: 0.28,
  });
  if (m.preset === 'flesh') {
    mat.sheen = 0.6;
    mat.sheenRoughness = 0.5;
    mat.sheenColor = new THREE.Color('#ff9c86');
  }
  if (m.preset === 'slime') {
    mat.iridescence = 0.35;
  }
  if (def.emissive > 0) {
    mat.emissive = new THREE.Color(m.color);
    mat.emissiveIntensity = def.emissive;
  }
  if (highlight) {
    mat.emissive = new THREE.Color(SELECT_COLOR);
    mat.emissiveIntensity = Math.max(0.1, def.emissive * 0.5);
  }
  if (painted) paintZones(mat, def.emissive > 0 && !highlight);
  return mat;}

/**
 * Sculpted parts can carry a `_paint` vertex attribute: linear RGB plus a mix
 * amount. Pupils, irises, teeth and tongues keep that colour while the rest of
 * the part follows the colour chosen in the editor.
 */
function paintZones(mat: THREE.MeshPhysicalMaterial, glowing: boolean) {
  mat.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader
      .replace('#include <common>', '#include <common>\nattribute vec4 _paint;\nvarying vec4 vPaint;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvPaint = _paint;');
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec4 vPaint;')
      .replace(
        '#include <color_fragment>',
        '#include <color_fragment>\nfloat paintMix = smoothstep(0.35, 0.65, vPaint.a);\ndiffuseColor.rgb = mix(diffuseColor.rgb, vPaint.rgb, paintMix);',
      )
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor = mix(roughnessFactor, 0.22, paintMix);')
      .replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor *= 1.0 - paintMix;')
      .replace(
        '#include <emissivemap_fragment>',
        `#include <emissivemap_fragment>\n${glowing ? 'totalEmissiveRadiance *= 1.0 - paintMix;' : ''}`,
      );
  };
  mat.customProgramCacheKey = () => `paint-${glowing}`;
}

export const isPainted = (o: THREE.Object3D) => {
  let found = false;
  o.traverse((c) => {
    if ((c as THREE.Mesh).isMesh && (c as THREE.Mesh).geometry.hasAttribute('_paint')) found = true;
  });
  return found;
};