// Run with the verified kit's film.js. Exercise the real painters without rendering.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const src = fs.readFileSync(process.argv[2], 'utf8');
const adapter = fs.readFileSync(__dirname + '/../worker.cjs', 'utf8');
const context = {require, performance, process: {argv: process.argv, env: {TURBO_JOB: __filename}}};
const init = adapter.slice(0, adapter.indexOf('registerHooks({load'))
  .replace("JSON.parse(fs.readFileSync(process.env.TURBO_JOB, 'utf8'))", '{}');
vm.runInNewContext(init, context);
const code = context.turbo.serve(src);
function painter(film) {
  const block = film.slice(film.indexOf(film === src ? 'if (!captions ||' : 'window.__turboCaption = null; if (!captions ||'), film.indexOf('window.stations ='));
  return new Function('window', 'R', 'g', 't', 'W', 'H', 'captions', 'return run(); function run(){' + block);
}
const raw = painter(src);
const watched = painter(code);
const words = [{w:'We',s:.15,e:.3},{w:'go!',s:.45,e:.65},{w:'"Home."',s:.77,e:.91}];
for (const style of ['rubik','old','rick']) {
  const model = {words,film:{caption_style:style,subtitle:{upper:true}}};
  const window = {};
  let draws = 0;
  for (let i=0; i<90; i++) {
    const t=i/60;
    function run(fn) {
      const calls=[];
      const g = new Proxy({measureText(){return {width:180}}},{
        get(obj,name){return obj[name] || ((...args)=>calls.push([name,...args]))},
        set(obj,name,value){calls.push([name,value]);obj[name]=value;return true}
      });
      fn(window,model,g,t,540,960,true);
      return calls;
    }
    const a=run(raw);
    const b=run(watched);
    assert.deepEqual(a,b);
    const draw=b.find(v=>v[0]==='fillText');
    if (draw) {
      draws++;
      assert.deepEqual(JSON.parse(JSON.stringify(window.__turboCaption)),
        {style,txt:draw[1],t,x:draw[2],y:draw[3]});
    } else assert.equal(window.__turboCaption,null);
  }
  assert.ok(draws);
  console.log(style, '90 identical call sequences,',draws,'painted timestamps');
}
