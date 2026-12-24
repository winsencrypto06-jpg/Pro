// Only opens an offline test page. No production code or assets.
const {chromium} = require('playwright');
const {existsSync} = require('node:fs');
const {join} = require('node:path');
const {strict: assert} = require('node:assert');

async function probe(out, binary) {
  const flags = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'];
  const executablePath = binary || chromium.executablePath();
  assert(existsSync(executablePath), 'Chromium executable unavailable');
  const browser = await chromium.launch({executablePath, args: flags, headless: true});
  try {
    const result = {
      playwright: require('playwright/package.json').version, executablePath,
      chromium: browser.version(), flags, probes: []
    };
    for (const [width, height] of [[540,960],[1080,1920]]) {
      const page = await browser.newPage({viewport: {width,height}, offline: true});
      const details = await page.evaluate(() => {
        const canvas = document.createElement('canvas');
        canvas.width = innerWidth;
        canvas.height = innerHeight;
        document.body.style.margin = 0;
        document.body.append(canvas);
        const gl = canvas.getContext('webgl2', {preserveDrawingBuffer:true, antialias:true});
        if (!gl) throw Error('WebGL2 unavailable');
        const ext = gl.getExtension('WEBGL_debug_renderer_info');
        if (!ext) throw Error('Renderer cannot be verified');
        window.clearProbe = (rgba) => {
          gl.clearColor(...rgba.map(x=>x/255));
          gl.clear(gl.COLOR_BUFFER_BIT);
          const pixel = new Uint8Array(4);
          gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,pixel);
          if (gl.getError() !== gl.NO_ERROR || gl.isContextLost()) throw Error('WebGL error');
          return Array.from(pixel);
        };
        return {
          version: gl.getParameter(gl.VERSION),
          renderer: gl.getParameter(ext.UNMASKED_RENDERER_WEBGL),
          size: [gl.drawingBufferWidth, gl.drawingBufferHeight],
          samples: gl.getParameter(gl.SAMPLES)
        };
      });
      assert.match(details.version, /WebGL 2/);
      assert.match(details.renderer, /SwiftShader/i);
      assert.deepEqual(details.size, [width,height]);
      details.readback = [];
      for (const [i, color] of [[255,0,0,255],[0,255,0,255],[0,0,255,255]].entries()) {
        const pixels = await page.evaluate(rgba => window.clearProbe(rgba), color);
        assert.deepEqual(pixels, color);
        details.readback.push(pixels);
        await page.screenshot({path: join(out, width+'-'+i+'.png'), timeout:15000});
      }
      result.probes.push(details);
      await page.close();
    }
    console.log(JSON.stringify(result));
  } finally {
    await browser.close();
  }
}
probe(process.argv[2],process.argv[3]).catch(err=>{console.error(err);process.exitCode=1;});
