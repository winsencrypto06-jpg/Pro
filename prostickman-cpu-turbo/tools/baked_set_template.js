// baked_set_template.js: a set whose surfaces wear the textures Blender baked (tools/bake_materials.py), drawn live by three.js.
// Copy to <film>/sets/<place>.js and set BASE_SET to the set it wraps (a kit set '/kit/sets/<name>.js' or the film's own '/ep/sets/<name>_base.js').
// The geometry, anchors and update() of the wrapped set stay exactly as they are; only the materials change.
const BASE_SET = '/kit/sets/platform.js';
const BAKED = '/ep/baked/';
const ROLE_MAT = { ground: 'turf', wood: 'wood_grain', metal: 'painted_metal_chipped', cloth: 'burlap', stone: 'cobble', brick: 'brick', plaster: 'plaster', roof: 'roof_tile' };   // same as film.js exportSet

export async function build(THREE, scene, film, ctx) {
  const base = await import(BASE_SET), built = (await base.build(THREE, scene, film, ctx)) || {};
  const man = await fetch(BAKED + 'baked.json').then(r => r.ok ? r.json() : {}).catch(() => ({}));
  const loader = new THREE.TextureLoader(), cache = {};
  const tex = (file, srgb) => cache[file] || (cache[file] = new Promise(res => loader.load(BAKED + file, t => {
    t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; res(t); }, undefined, () => res(null))));
  scene.updateMatrixWorld(true); let n = 0;
  const meshes = []; scene.traverse(o => { if (o.isMesh && !o.isInstancedMesh && !o.userData.noExport && o.geometry?.attributes?.position) meshes.push(o); });
  for (const o of meshes) {
    const m0 = Array.isArray(o.material) ? o.material[0] : o.material; if (!m0?.color) continue;
    const key = (o.userData.mat || ROLE_MAT[o.userData.role]) + '_' + m0.color.getHexString(), b = man[key]; if (!b) continue;
    const [col, nrm] = await Promise.all([tex(b.col, true), tex(b.nrm, false)]); if (!col) continue;
    // world-metre box projection, so one baked 2 m tile repeats at real size on every surface
    const g = o.geometry.clone(), P = g.attributes.position, N = g.attributes.normal || (g.computeVertexNormals(), g.attributes.normal);
    const uv = new Float32Array(P.count * 2), v = new THREE.Vector3(), nn = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(o.matrixWorld), s = 1 / (b.tile_m || 2);
    for (let i = 0; i < P.count; i++) {
      v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); nn.fromBufferAttribute(N, i).applyMatrix3(nm);
      const ax = Math.abs(nn.x), ay = Math.abs(nn.y), az = Math.abs(nn.z);
      const [a, c] = ay >= ax && ay >= az ? [v.x, v.z] : ax >= az ? [v.z, v.y] : [v.x, v.y];
      uv[2 * i] = a * s; uv[2 * i + 1] = c * s;
    }
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); o.geometry = g;
    const m = m0.clone(); m.color.set(0xffffff); m.map = col; if (nrm && 'normalMap' in m) { m.normalMap = nrm; m.normalScale = new THREE.Vector2(1, 1); } m.needsUpdate = true;
    o.material = Array.isArray(o.material) ? o.material.map(() => m) : m; n++;
  }
  console.log(`baked set: ${n} meshes wear Blender textures (${Object.keys(man).length} baked materials)`);
  return built;
}
