// For the heavy stress fixture only. Keep all original page and screenshot options.
// Only extend the automation timeout. Invoked with NODE_OPTIONS=--require=.../timeout.cjs.
if (process.argv[1]?.endsWith('render_gpu.mjs')) {
  const {chromium}=require('node:module').createRequire(process.argv[1])('playwright');
  const launch=chromium.launch.bind(chromium);
  chromium.launch=async (...args)=>{
    const b=await launch(...args);
    const newPage=b.newPage.bind(b);
    b.newPage=async (...options)=>{
      const p=await newPage(...options);
      p.setDefaultTimeout(240000);
      console.log('QA: Playwright timeout extended to 240000 ms');
      return p;
    };
    return b;
  };
}
