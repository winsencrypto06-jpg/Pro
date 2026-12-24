// baked_hero_template.js: mode A+ set. Copy to <film>/sets/<place>.js and set the three constants.
// The wrapped set is built as usual; the HERO group (by name) is swapped for the GLB that tools/bake_hero.py baked in Blender
// (unique-UV colour with AO, normal and roughness maps, drawn with MeshStandardMaterial), and every other tagged surface wears the
// tiling textures of tools/bake_materials.py, also as MeshStandardMaterial. A sky/ground hemisphere light gives the PBR surfaces fill.
const BASE_SET = '/ep/sets/tiger_base.js';
const HERO = { name: 'tiger2', glb: '/ep/baked_hero/tiger2.glb', lit: false, shadow: .45 };   // lit: true = BAKED LIGHTING (DIBIKINGERAK_RULES 11m): a STATIC hero/room baked with bake_hero.py --light is drawn with its baked light (MeshBasicMaterial) plus a shadow catcher, so cards still throw real-time shadows on it
const BAKED = '/ep/baked/';
const ROLE_MAT = { ground: 'turf', wood: 'wood_grain', metal: 'painted_metal_chipped', cloth: 'burlap', stone: 'cobble', brick: 'brick', plaster: 'plaster', roof: 'roof_tile' };

export async function build(THREE, scene, film, ctx) {
  const base = await import(BASE_SET), built = (await base.build(THREE, scene, film, ctx)) || {};
  const { GLTFLoader } = await import('/kit/vendor/GLTFLoader.js');
  scene.updateMatrixWorld(true);
  // 1. the hero: keep its three.js-only decals (noExport canvas planes), hide the kit model, add the Blender-baked one
  const H = scene.getObjectByName(HERO.name);
  if (H) {
    const keep = []; H.traverse(o => { if (o.isMesh && o.userData.noExport) keep.push(o); });
    for (const o of keep) scene.attach(o);
    H.visible = false;
    const g = await new Promise(res => new GLTFLoader().load(HERO.glb, res, undefined, () => res(null)));
    /* 2026-11-23: no baked GLB (bake timed out or failed, tools/run_bake.py) -> the kit hero is shown again after step 2, with its own materials */
    if (!g) { H.userData._noGlb = true; } else { g.scene.traverse(o => { if (!o.isMesh) return; o.castShadow = o.receiveShadow = true; o.userData.noExport = true;
      const m = o.material; if (m.map) m.map.anisotropy = 8; if (m.normalMap) m.normalScale.set(1, -1); m.envMapIntensity = .6; });
    if (HERO.lit) {   // BAKED LIGHTING: <atlas>_lit.png from bake_log.json replaces the live shading; real-time light no longer double-lights it
      const dirB = HERO.glb.slice(0, HERO.glb.lastIndexOf('/') + 1), logB = await fetch(dirB + 'bake_log.json').then(r => r.ok ? r.json() : {}).catch(() => ({})), meshes = []; g.scene.traverse(o => { if (o.isMesh) meshes.push(o); });
      for (const o of meshes) { const key = Object.keys(logB).find(k => k !== '_total_sec' && (o.name === k || o.name.startsWith(k) || (o.parent && o.parent.name.startsWith(k)))), f = key && logB[key].files && logB[key].files.lit; if (!f) continue;
        const t = await new Promise(res => new THREE.TextureLoader().load(dirB + f, res, undefined, () => res(null))); if (!t) continue; t.flipY = false; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
        o.material = new THREE.MeshBasicMaterial({ map: t, side: o.material.side }); o.receiveShadow = false;
        const catcher = new THREE.Mesh(o.geometry, new THREE.ShadowMaterial({ opacity: HERO.shadow ?? .45, depthWrite: false })); catcher.receiveShadow = true; catcher.userData.noExport = true; catcher.renderOrder = 1; o.add(catcher); } }
    scene.add(g.scene); }
  }
  // 2. the rest of the set: Blender-baked tiling textures on PBR materials (world-metre box projection)
  const man = await fetch(BAKED + 'baked.json').then(r => r.ok ? r.json() : {}).catch(() => ({}));
  const loader = new THREE.TextureLoader(), cache = {};
  const tex = (file, srgb) => cache[file] || (cache[file] = new Promise(res => loader.load(BAKED + file, t => { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; res(t); }, undefined, () => res(null))));
  const meshes = []; scene.traverse(o => { if (o.isMesh && !o.isInstancedMesh && !o.userData.noExport && o.visible && o.geometry?.attributes?.position) { let p = o, vis = true; while (p) { if (p.visible === false) vis = false; p = p.parent; } if (vis) meshes.push(o); } });
  for (const o of meshes) {
    const m0 = Array.isArray(o.material) ? o.material[0] : o.material; if (!m0?.color) continue;
    const key = (o.userData.mat || ROLE_MAT[o.userData.role]) + '_' + m0.color.getHexString(), b = man[key]; if (!b) continue;
    const [col, nrm] = await Promise.all([tex(b.col, true), tex(b.nrm, false)]); if (!col) continue;
    const g = o.geometry.clone(), P = g.attributes.position, N = g.attributes.normal || (g.computeVertexNormals(), g.attributes.normal);
    const uv = new Float32Array(P.count * 2), v = new THREE.Vector3(), nn = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(o.matrixWorld), s = 1 / (b.tile_m || 2);
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); nn.fromBufferAttribute(N, i).applyMatrix3(nm);
      const ax = Math.abs(nn.x), ay = Math.abs(nn.y), az = Math.abs(nn.z), [a, c] = ay >= ax && ay >= az ? [v.x, v.z] : ax >= az ? [v.z, v.y] : [v.x, v.y]; uv[2 * i] = a * s; uv[2 * i + 1] = c * s; }
    g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); o.geometry = g;
    o.material = new THREE.MeshStandardMaterial({ map: col, normalMap: nrm || null, roughness: /metal|brass/.test(key) ? .45 : .92, metalness: /^(metal|brass)/.test(key) ? .6 : 0, side: m0.side });
  }
  // 3. fill light for the PBR surfaces: sky from above, warm sand bounce from below (Blender gets this from its world and bounces)
  if (H && H.userData._noGlb) H.visible = true;
  const hemi = new THREE.HemisphereLight(0x9cc3ff, 0xd8b98a, .9); hemi.name = 'baked_fill'; scene.add(hemi);
  console.log(`baked hero set: hero ${!H ? 'NOT FOUND' : H.userData._noGlb ? 'NO GLB, kit model kept' : 'swapped'}, ${meshes.length} set meshes checked`);
  return built;
}
