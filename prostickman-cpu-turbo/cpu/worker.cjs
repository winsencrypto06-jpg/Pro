// Runtime adapter for exactly one known rendering entry point. Never writes kit files.
const {registerHooks} = require('node:module');
const fs = require('node:fs');
const {createHash} = require('node:crypto');
const {pathToFileURL} = require('node:url');
const main = pathToFileURL(process.argv[1]).href;
const entry = '12591297c5e9b285e3948183e1f3eeb31d08726468bc60a84ccc2dee4bc670c6';
const job = JSON.parse(fs.readFileSync(process.env.TURBO_JOB, 'utf8'));
const start = performance.now();
const log = (kind, data) => fs.appendFileSync(job.events, JSON.stringify({kind,ms:performance.now()-start,...data})+'\n');

function replace(source, before, after) {
  if (source.split(before).length !== 2) throw Error('Unexpected kit version');
  return source.replace(before, () => after);
}

globalThis.turbo = {
  log, errors: [],
  // Only available as an isolated experiment. Same LRU key and original miss path.
  serve(source) {
    if (job.lazy) source = replace(source, 'texture(key, svgFor(card.entry, st), scale)',
      "texture(key, R.tex.has(key + '@' + scale) ? null : svgFor(card.entry, st), scale)");
    // Observe only the three final caption paint calls. Leave the canvas untouched.
    source = replace(source, 'if (!captions ||', 'window.__turboCaption = null; if (!captions ||');
    for (const [style, args] of [['rubik','x, y'],['old','W / 2, H * .67'],['rick','W / 2, y']]) {
      const paint = 'g.fillText(txt, ' + args + ');';
      source = replace(source, paint, paint + ' window.__turboCaption={style:"' + style + '",txt,t,x:(' +
        args.split(', ')[0] + '),y:(' + args.split(', ')[1] + ')};');
    }
    if (job.graph === 'static') {
      source = replace(source, 'const built = (await mod.build(THREE, scene, film, ctx)) || {};',
        `const pre = new Set(scene.children);
        const built = (await mod.build(THREE, scene, film, ctx)) || {};
        for (const group of scene.children) if (!pre.has(group)) group.traverse(o=>{
          if (o.isMesh && !o.name.startsWith('clock_hand')) {
            o.updateMatrix(); o.matrixAutoUpdate=false;
          }
        });`);
    }
    if (job.graph === 'mask') {
      // Same traversal order, membership changes invalidate this list.
      source = replace(source, 'const seeThru = []; pl.scene.traverse(o => {',
        `const seeThru = [];
        if (!pl._maskNodes) {
          const invalidate = pl._maskInvalidate ||= () => {pl._maskNodes=null;};
          const nodes = [];
          pl.scene.traverse(o => {
            o.addEventListener('childadded', invalidate);
            o.addEventListener('childremoved', invalidate);
            if (o.isMesh || o.isSprite || o.isPoints || o.isLine) nodes.push(o);
          });
          pl._maskNodes=nodes;
        }
        pl._maskNodes.forEach(o => {`);
    }
    return source;
  },
  async guard(page, base) {
    page.on('pageerror', e => this.errors.push(e.message));
    page.on('console', m => {
      if (m.type()==='error' || (m.type()==='warning' && !/GL Driver Message|fallback to software WebGL/.test(m.text())))
        this.errors.push(m.text());
    });
    page.on('response', r => {if (r.status() >= 400) this.errors.push(r.status()+' '+r.url());});
    await page.route('**/*', route => {
      const url = new URL(route.request().url());
      if (url.origin === base || ['data:', 'blob:'].includes(url.protocol)) return route.continue();
      this.errors.push('Not a local asset: '+url.origin);
      return route.abort();
    });
  },
  check() { if (this.errors.length) throw Error(this.errors.join('\n').slice(0,1500)); },
  async run({page, stage, grab, info, glInfo, browser, W, H, CACHE}) {
    this.check();
    if (!/SwiftShader/i.test(glInfo.renderer) || !/WebGL 2/.test(glInfo.version)
        || W!==job.size[0] || H!==job.size[1] || info.fps!==job.fps || info.frames!==job.length)
      throw Error('Quality lock: unexpected timeline, dimensions or WebGL device');
    log('ready',{glInfo, info, browser:browser.version(),cache:CACHE});
    const cdp = job.capture==='cdp' ? await page.context().newCDPSession(page) : null;
    for (const g of job.indices) {
      const f = g / (60 / info.fps);
      const t = performance.now();
      const caption = await page.evaluate(async x => {
        await window.renderFrame(x);
        return window.__turboCaption;
      }, f);
      const draw = performance.now()-t;
      this.check();
      if (job.warm && g < job.first) {log('warm',{g,f,draw});continue;}
      const path = job.dir + '/' + g + '.png';
      const a = performance.now();
      let bytes;
      // The original canvas path includes file IO. Screenshot returns the PNG buffer directly.
      if (job.capture==='canvas') await grab(path,false);
      else if (cdp) {
        const result = await cdp.send('Page.captureScreenshot', {format:'png',fromSurface:true,optimizeForSpeed:true});
        bytes = Buffer.from(result.data,'base64');
      } else bytes = await stage.screenshot({type:'png',timeout:job.timeout});
      const b = performance.now();
      this.check();
      if (bytes) fs.writeFileSync(path,bytes,{flag:'wx'});
      log('frame',{g,f,caption,draw,capture:b-a,write:performance.now()-b});
    }
  }
};
registerHooks({load(url, ctx, next) {
  const result = next(url,ctx);
  if (url !== main) return result;
  let s = Buffer.from(result.source).toString('utf8');
  if (createHash('sha256').update(s).digest('hex') !== entry) throw Error('Unsupported renderer');
  const begin = s.indexOf("if (has('--frames')) {");
  if (begin<0) throw Error('Worker hook not found');
  // Keep all original player setup, seed, software flags, server and shader patches.
  s = s.slice(0,begin);
  s = replace(s, "let s = fs.readFileSync(f, 'utf8');", "let s = turbo.serve(fs.readFileSync(f, 'utf8'));");
  s = replace(s, 'const browser = SOFT', "turbo.log('launch'); const browser = SOFT");
  s = replace(s, 'await page.goto(', "turbo.log('browser'); await turbo.guard(page,BASE); await page.goto(");
  s = replace(s, 'const info = await', "turbo.log('scene'); const info = await");
  if (job.shm) s = replace(s, 'await chromium.launch()', "await chromium.launch({ignoreDefaultArgs:['--disable-dev-shm-usage']})");
  if (job.cached) {
    const a = s.indexOf('fs.rmSync(CACHE,'), b = s.indexOf('const SHEETS =');
    if (a<0 || b<=a) throw Error('Puppet cache hook not found');
    s = s.slice(0,a)+s.slice(b);
  }
  s += 'try { await turbo.run({page,stage,grab,info,glInfo,browser,W,H,CACHE}); } finally { await browser.close(); server.close(); }';
  return {...result,source:s};
}});
