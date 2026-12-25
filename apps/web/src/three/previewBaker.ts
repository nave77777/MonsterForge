import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { materialFromPreset, type AssetRecord } from '@monsterforge/shared';
import { isPainted, makePartMaterial } from './materials';

/**
 * Renders catalog preview images in the browser (transparent PNG, 3/4 view).
 * One shared offscreen renderer; call dispose() when finished.
 */
export class PreviewBaker {
  private renderer: THREE.WebGLRenderer;
  private scene = new THREE.Scene();
  private camera = new THREE.PerspectiveCamera(30, 1, 0.01, 100);
  private loader = new GLTFLoader();

  constructor(size = 384) {
    this.renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
    this.renderer.setSize(size, size, false);
    this.renderer.setClearColor(0x000000, 0);
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    const pmrem = new THREE.PMREMGenerator(this.renderer);
    this.scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
    const key = new THREE.DirectionalLight('#fff1e2', 2.2);
    key.position.set(3, 5, 4);
    const rim = new THREE.DirectionalLight('#6fdcff', 1.6);
    rim.position.set(-4, 2, -4);
    this.scene.add(key, rim, new THREE.AmbientLight('#ffffff', 0.25));
  }

  async render(asset: AssetRecord): Promise<string> {
    const gltf = await this.loader.loadAsync(asset.modelUrl);
    const obj = gltf.scene;
    const mat = makePartMaterial(materialFromPreset(asset.defaultMaterial, asset.defaultColor), false, isPainted(obj));
    obj.traverse((o) => {
      if ((o as THREE.Mesh).isMesh) (o as THREE.Mesh).material = mat;
    });
    this.scene.add(obj);

    const box = new THREE.Box3().setFromObject(obj);
    const sphere = box.getBoundingSphere(new THREE.Sphere());
    const dir = new THREE.Vector3(0.75, 0.45, 1).normalize();
    const dist = sphere.radius / Math.sin(THREE.MathUtils.degToRad(this.camera.fov / 2)) * 1.05;
    this.camera.position.copy(sphere.center).addScaledVector(dir, dist);
    this.camera.near = dist / 100;
    this.camera.far = dist * 10;
    this.camera.updateProjectionMatrix();
    this.camera.lookAt(sphere.center);

    this.renderer.render(this.scene, this.camera);
    const url = this.renderer.domElement.toDataURL('image/png');

    this.scene.remove(obj);
    mat.dispose();
    obj.traverse((o) => (o as THREE.Mesh).geometry?.dispose());
    return url;
  }

  dispose() {
    this.renderer.dispose();
    this.renderer.forceContextLoss();
  }
}
