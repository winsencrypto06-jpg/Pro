// WORLD_REALISM_KIT.MJS (dibikingerak-pro Visual Benchmark V2 — Locked 2026-12-14)
// Reusable Full Three.js (Rencana A) photorealistic world toolkit:
//   - makePbrSet()             : 2K Poly Haven PBR material with anti-glitter matte option for gravel/asphalt
//   - injectWeatheringShader() : world-space panel seams, multi-tone surface break-up & Z/Y-height mud splatter
//   - createPlanarMirrorWater(): real-time planar mirror WebGLRenderTarget water with wind ripples & Fresnel sun glint
//   - createSparkBurst()       : hot incandescent metal sparks + additive core + dynamic orange PointLight
//   - placePhotogrammetryGLB() : optimized Poly Haven GLB placer with sRGB, double-sided alphaTest foliage & shadows

export function loadTiledTex(THREE, texLoader, url, srgb = true, repX = 1, repY = 1) {
  const t = texLoader.load(url);
  t.wrapS = t.wrapT = THREE.RepeatWrapping;
  t.repeat.set(repX, repY);
  t.anisotropy = 8;
  if (srgb) t.colorSpace = THREE.SRGBColorSpace;
  return t;
}

export function makePbrSet(THREE, texLoader, baseDir, repX = 1, repY = 1, opts = {}) {
  const base = baseDir.endsWith('/') ? baseDir : baseDir + '/';
  const antiGlitter = !!opts.antiGlitter;
  return new THREE.MeshStandardMaterial({
    map: loadTiledTex(THREE, texLoader, base + 'Diffuse.jpg', true, repX, repY),
    normalMap: loadTiledTex(THREE, texLoader, base + 'nor_gl.jpg', false, repX, repY),
    normalScale: new THREE.Vector2(opts.nScale ?? (antiGlitter ? 0.90 : 1.15), opts.nScale ?? (antiGlitter ? 0.90 : 1.15)),
    roughnessMap: antiGlitter ? null : loadTiledTex(THREE, texLoader, base + 'Rough.jpg', false, repX, repY),
    color: new THREE.Color(opts.tint || '#ffffff'),
    roughness: opts.rough ?? (antiGlitter ? 0.96 : 1.0),
    metalness: opts.metal ?? 0.02,
    envMapIntensity: opts.env ?? (antiGlitter ? 0.22 : 0.85),
  });
}

// Injects world-space panel seams, optional camo/grime color break-up, and Y-height battlefield mud splatter
export function injectWeatheringShader(mat, opts = {}) {
  const mudHeight = opts.mudHeight ?? 1.15;
  const mudStrength = opts.mudStrength ?? 0.85;
  const seamStrength = opts.seamStrength ?? 0.45;
  const seamScale = opts.seamScale ?? 0.85;
  const mudColA = opts.mudColA || [0.14, 0.10, 0.06];
  const mudColB = opts.mudColB || [0.24, 0.17, 0.10];

  mat.onBeforeCompile = (shader) => {
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>\nvarying vec3 vWrWorldP;\nvarying vec3 vWrLocalP;`)
      .replace('#include <worldpos_vertex>', `#include <worldpos_vertex>\nvWrWorldP = (modelMatrix * vec4(transformed, 1.0)).xyz;\nvWrLocalP = position;`);

    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', `#include <common>
        varying vec3 vWrWorldP;
        varying vec3 vWrLocalP;
        float wrH31(vec3 p){ p = fract(p * 0.1031); p += dot(p, p.yzx + 33.33); return fract((p.x + p.y) * p.z); }
        float wrN3(vec3 x){
          vec3 i = floor(x), f = fract(x); f = f*f*(3.0-2.0*f);
          return mix(mix(mix(wrH31(i+vec3(0,0,0)),wrH31(i+vec3(1,0,0)),f.x), mix(wrH31(i+vec3(0,1,0)),wrH31(i+vec3(1,1,0)),f.x), f.y),
                     mix(mix(wrH31(i+vec3(0,0,1)),wrH31(i+vec3(1,0,1)),f.x), mix(wrH31(i+vec3(0,1,1)),wrH31(i+vec3(1,1,1)),f.x), f.y), f.z);
        }
        float wrFbm(vec3 p){ return 0.5*wrN3(p) + 0.25*wrN3(p*2.1) + 0.125*wrN3(p*4.3); }
      `)
      .replace('#include <color_fragment>', `#include <color_fragment>
        // Panel seam darkening
        vec3 gp = abs(fract(vWrLocalP * ${seamScale.toFixed(2)} + 0.5) - 0.5);
        float seam = 1.0 - smoothstep(0.0, 0.020, min(gp.x, min(gp.y, gp.z)));
        diffuseColor.rgb *= (1.0 - seam * ${seamStrength.toFixed(2)});
        // Lower-height mud/grime buildup
        float mn = wrFbm(vWrWorldP * 3.8);
        float mudMask = 1.0 - smoothstep(0.22, ${mudHeight.toFixed(2)}, vWrWorldP.y + mn * 0.52);
        vec3 mudCol = mix(vec3(${mudColA.join(',')}), vec3(${mudColB.join(',')}), wrN3(vWrWorldP * 11.0));
        diffuseColor.rgb = mix(diffuseColor.rgb, mudCol, mudMask * ${mudStrength.toFixed(2)});
      `)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        float mnR = wrFbm(vWrWorldP * 3.8);
        float mudR = 1.0 - smoothstep(0.22, ${mudHeight.toFixed(2)}, vWrWorldP.y + mnR * 0.52);
        roughnessFactor = clamp(mix(max(0.56, roughnessFactor), 0.95, mudR), 0.52, 0.96);
      `);
  };
  return mat;
}

// True Real-Time Planar Mirror Water for Three.js (puddles, lakes, wet plazas)
// Call water.update(t, R, scene) inside set's update(f, t, R)!
export function createPlanarMirrorWater(THREE, opts = {}) {
  const size = opts.size ?? 6.8;
  const waterY = opts.y ?? -0.02;
  const rtSize = opts.rtSize ?? 1024;
  const sunDir = new THREE.Vector3(...(opts.sunDir || [-13, 12, 9])).normalize();
  const waterRT = new THREE.WebGLRenderTarget(rtSize, rtSize, { type: THREE.HalfFloatType, samples: 2 });
  const mirrorCam = new THREE.PerspectiveCamera();

  const rippleTex = (() => {
    const c = document.createElement('canvas'); c.width = c.height = 256;
    const g = c.getContext('2d'), img = g.createImageData(256, 256);
    for (let y = 0; y < 256; y++) for (let x = 0; x < 256; x++) {
      const u = x / 256 * Math.PI * 2, v = y / 256 * Math.PI * 2;
      const dx = Math.cos(u * 4 + v * 2) * 0.4 + Math.cos(u * 9 - v * 7) * 0.25 + Math.sin(u * 15 + v * 11) * 0.15;
      const dy = Math.sin(v * 5 - u * 3) * 0.4 + Math.sin(v * 10 + u * 6) * 0.25 + Math.cos(v * 14 - u * 9) * 0.15;
      const idx = (y * 256 + x) * 4;
      img.data[idx] = Math.round(128 + dx * 32); img.data[idx + 1] = Math.round(128 + dy * 32);
      img.data[idx + 2] = 255; img.data[idx + 3] = 255;
    }
    g.putImageData(img, 0, 0);
    const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
  })();

  const mat = new THREE.ShaderMaterial({
    uniforms: {
      tReflect: { value: waterRT.texture },
      tRipple: { value: rippleTex },
      uMatTex: { value: new THREE.Matrix4() },
      uTime: { value: 0 },
      uSunDir: { value: sunDir },
      uRippleAmp: { value: opts.rippleAmp ?? 0.0085 },
      uWaterTint: { value: new THREE.Color(opts.tint || '#0d171c') },
    },
    vertexShader: `
      uniform mat4 uMatTex; varying vec4 vRefUv; varying vec3 vWPos; varying vec2 vUv;
      void main() { vUv = uv; vec4 wp = modelMatrix * vec4(position, 1.0); vWPos = wp.xyz; vRefUv = uMatTex * wp; gl_Position = projectionMatrix * viewMatrix * wp; }
    `,
    fragmentShader: `
      uniform sampler2D tReflect, tRipple; uniform float uTime, uRippleAmp; uniform vec3 uSunDir, uWaterTint;
      varying vec4 vRefUv; varying vec3 vWPos; varying vec2 vUv;
      void main() {
        vec2 n1 = texture2D(tRipple, vUv * 4.5 + vec2(uTime * 0.04, uTime * 0.025)).rg * 2.0 - 1.0;
        vec2 n2 = texture2D(tRipple, vUv * 8.5 - vec2(uTime * 0.03, -uTime * 0.04)).rg * 2.0 - 1.0;
        vec2 rip = (n1 + n2) * uRippleAmp;
        vec2 ruv = vRefUv.xy / max(vRefUv.w, 0.0001) + rip;
        vec3 refl = texture2D(tReflect, clamp(ruv, 0.002, 0.998)).rgb;
        vec3 V = normalize(cameraPosition - vWPos), N = normalize(vec3(rip.x * 6.0, 1.0, rip.y * 6.0));
        float fresnel = clamp(0.28 + 0.72 * pow(1.0 - max(dot(N, V), 0.0), 3.2), 0.0, 0.96);
        vec3 H = normalize(uSunDir + V);
        float spec = pow(max(dot(N, H), 0.0), 220.0) * 2.2;
        gl_FragColor = vec4(mix(uWaterTint, refl * 0.94, fresnel) + vec3(1.0, 0.96, 0.85) * spec, 1.0);
      }
    `,
  });

  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(size, size), mat);
  mesh.rotation.x = -Math.PI / 2;
  mesh.position.set(opts.x ?? 0, waterY, opts.z ?? 0);
  mesh.userData.isWater = true;

  function update(t, R, scene) {
    mat.uniforms.uTime.value = t;
    mesh.visible = false;
    const cam = R.camera;
    mirrorCam.copy(cam);
    mirrorCam.position.set(cam.position.x, 2 * waterY - cam.position.y, cam.position.z);
    const fwd = new THREE.Vector3(0, 0, -1).applyQuaternion(cam.quaternion);
    const tgt = cam.position.clone().add(fwd);
    tgt.y = 2 * waterY - tgt.y;
    mirrorCam.up.set(0, -1, 0);
    mirrorCam.lookAt(tgt);
    mirrorCam.updateMatrixWorld(true);
    mirrorCam.updateProjectionMatrix();

    const bias = new THREE.Matrix4().set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1);
    bias.multiply(mirrorCam.projectionMatrix);
    bias.multiply(mirrorCam.matrixWorldInverse);
    mat.uniforms.uMatTex.value.copy(bias);

    const prevRT = R.renderer.getRenderTarget();
    R.renderer.setRenderTarget(waterRT);
    R.renderer.clear();
    R.renderer.render(scene, mirrorCam);
    R.renderer.setRenderTarget(prevRT);
    mesh.visible = true;
  }

  return { mesh, mat, update };
}

// Hot Incandescent Metallic Spark Burst + Practical Orange Light (for ricochets, welding, grinding, collisions)
export function createSparkBurst(THREE, pos = [0, 1, 0], opts = {}) {
  const group = new THREE.Group();
  group.position.set(...pos);
  const count = opts.count ?? 26;
  const radius = opts.radius ?? 0.65;

  const glowTex = (() => {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64);
    gr.addColorStop(0, 'rgba(255,255,240,1)'); gr.addColorStop(0.25, 'rgba(255,195,85,0.85)');
    gr.addColorStop(0.6, 'rgba(255,105,25,0.28)'); gr.addColorStop(1, 'rgba(255,80,0,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
    return new THREE.CanvasTexture(c);
  })();

  const light = new THREE.PointLight(opts.lightColor || '#ff9838', opts.lightIntensity ?? 7.5, opts.lightRange ?? 3.2, 1.6);
  light.position.set(0.05, 0.08, 0.16);
  group.add(light);

  const core = new THREE.Sprite(new THREE.SpriteMaterial({
    map: glowTex, color: '#fff4c2', blending: THREE.AdditiveBlending, transparent: true, opacity: 0.92, depthWrite: false, toneMapped: false,
  }));
  core.scale.setScalar(opts.coreSize ?? 0.52);
  group.add(core);

  const mA = new THREE.MeshBasicMaterial({ color: '#ffbe4a', blending: THREE.AdditiveBlending, transparent: true, opacity: 0.95, depthWrite: false, toneMapped: false });
  const mB = new THREE.MeshBasicMaterial({ color: '#fff6d0', blending: THREE.AdditiveBlending, transparent: true, opacity: 1.0, depthWrite: false, toneMapped: false });
  const sparks = [];
  for (let i = 0; i < count; i++) {
    const a1 = -0.35 + ((i * 37) % 100) / 100 * 1.95;
    const a2 = -0.45 + ((i * 53) % 100) / 100 * 1.45;
    const speed = 1.4 + ((i * 19) % 100) / 100 * 2.1;
    const phase = ((i * 41) % 100) / 100;
    const life = 0.42 + ((i * 23) % 100) / 100 * 0.35;
    const len = 0.08 + ((i * 29) % 100) / 100 * 0.14;
    const v0 = new THREE.Vector3(Math.cos(a1) * Math.cos(a2), Math.sin(a2) + 0.55, Math.sin(a1) * Math.cos(a2) + 0.55).normalize().multiplyScalar(speed);
    const s = new THREE.Mesh(new THREE.CylinderGeometry(0.004, 0.009, len, 5), i % 3 === 0 ? mB : mA);
    group.add(s);
    sparks.push({ mesh: s, v0, phase, life });
  }

  // Dynamic per-frame animation: parabolic gravity trajectories + flickering core & PointLight (0 token overhead!)
  const upVec = new THREE.Vector3(0, 1, 0), vel = new THREE.Vector3();
  const baseInt = opts.lightIntensity ?? 7.5, baseCore = opts.coreSize ?? 0.52;
  function update(t, active = true) {
    group.visible = active;
    if (!active) return;
    const flick = 0.72 + 0.28 * Math.sin(t * 47.0) * Math.cos(t * 29.0);
    light.intensity = baseInt * flick;
    core.scale.setScalar(baseCore * (0.82 + 0.28 * flick));
    for (const sp of sparks) {
      const age = ((t / sp.life + sp.phase) % 1.0) * sp.life;
      const u = age / sp.life;
      // Parabolic gravity flight: p = v0*t + 0.5*g*t^2
      const px = sp.v0.x * age * 0.55;
      const py = sp.v0.y * age * 0.55 - 2.6 * age * age;
      const pz = sp.v0.z * age * 0.55;
      sp.mesh.position.set(px, py, pz);
      vel.set(sp.v0.x * 0.55, sp.v0.y * 0.55 - 5.2 * age, sp.v0.z * 0.55).normalize();
      sp.mesh.quaternion.setFromUnitVectors(upVec, vel);
      sp.mesh.scale.set(1 - u * 0.5, Math.max(0.25, 1.15 - u * 0.75), 1 - u * 0.5);
    }
  }
  update(0.18, true);
  return { group, light, core, update };
}

// GPU Vertex-Shader Wind Sway for Trees & Grass (0 Token Overhead — runs 100% on GPU every frame!)
export function applyWindSway(obj, opts = {}) {
  const amp = opts.amp ?? 0.085;
  const freq = opts.freq ?? 1.85;
  const minY = opts.minY ?? 0.25;
  const maxY = opts.maxY ?? 5.5;
  const uniform = { value: 0 };
  obj.traverse((o) => {
    if (!o.isMesh || !o.material) return;
    const mats = Array.isArray(o.material) ? o.material : [o.material];
    for (const m of mats) {
      if (m.userData._windPatched) continue;
      m.userData._windPatched = true;
      const prev = m.onBeforeCompile;
      m.onBeforeCompile = (shader) => {
        if (prev) prev(shader);
        shader.uniforms.uWindTime = uniform;
        shader.vertexShader = shader.vertexShader
          .replace('#include <common>', `#include <common>\nuniform float uWindTime;`)
          .replace('#include <begin_vertex>', `#include <begin_vertex>
            vec3 wTmp = (modelMatrix * vec4(transformed, 1.0)).xyz;
            float wH = clamp((wTmp.y - ${minY.toFixed(2)}) / ${(maxY - minY).toFixed(2)}, 0.0, 1.0);
            float wPhase = wTmp.x * 0.7 + wTmp.z * 0.55;
            float gust = sin(uWindTime * ${freq.toFixed(2)} + wPhase) * 0.7 + sin(uWindTime * ${(freq * 2.35).toFixed(2)} + wPhase * 2.1) * 0.3;
            transformed.x += gust * ${amp.toFixed(4)} * wH * wH;
            transformed.z += cos(uWindTime * ${(freq * 1.3).toFixed(2)} + wPhase) * ${(amp * 0.55).toFixed(4)} * wH * wH;
          `);
      };
    }
  });
  return { update: (t) => { uniform.value = t; } };
}

export function placePhotogrammetryGLB(THREE, gltf, scene, x, yp, z, ryDeg = 0, sc = 1.0, envInt = 0.72) {
  const g = gltf.scene.clone(true);
  g.traverse((o) => {
    if (!o.isMesh) return;
    o.castShadow = true;
    o.receiveShadow = true;
    if (o.material) {
      o.material = o.material.clone();
      if (o.material.map) o.material.map.colorSpace = THREE.SRGBColorSpace;
      if (o.material.alphaMap || /leaf|needle|foliage|branch|grass/i.test(o.name + (o.material.name || ''))) {
        o.material.alphaTest = 0.35;
        o.material.side = THREE.DoubleSide;
      }
      o.material.envMapIntensity = envInt;
    }
  });
  g.position.set(x, z, -yp);
  g.rotation.y = THREE.MathUtils.degToRad(ryDeg);
  g.scale.setScalar(sc);
  scene.add(g);
  return g;
}
