/** Local smoke test of generated A/B pages using the project's Playwright dependency. */
const {chromium} = require('playwright-core');
const {pathToFileURL} = require('node:url');
const assert = require('node:assert/strict');
(async () => {
  const browser=await chromium.launch({channel:process.env.PVM_BROWSER || 'msedge',headless:true});
  try {
    const page=await browser.newPage({viewport:{width:960,height:900}});
    const errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    await page.goto(pathToFileURL(process.argv[2]).href);
    await page.waitForFunction(()=>[...document.querySelectorAll('video')].every(v=>v.readyState>=2),null,{timeout:12000});
    const videos=()=>page.locator('video').evaluateAll(vs=>vs.map(v=>[v.currentTime,v.muted]));
    assert.deepEqual((await videos()).map(v=>v[1]),[true,false]);
    await page.click('#sound');
    assert.deepEqual((await videos()).map(v=>v[1]),[false,true]);
    await page.click('#toggle');
    await page.waitForFunction(()=>document.querySelector('video').currentTime>.24,null,{timeout:5000});
    await page.click('#toggle');
    const before=Number(await page.inputValue('#seek'));
    await page.click('#next');
    assert.equal(Number(await page.inputValue('#seek')),before+1);
    await page.click('#back');
    const [[a],[b]]=await videos();
    assert.ok(Math.abs(a-b)<.02);
    assert.equal(Number(await page.inputValue('#seek')),before);
    for (const width of [960,390]) {
      await page.setViewportSize({width,height:844});
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
    }
    assert.deepEqual(errors,[]);
    console.log("Pair review OK",a,b);
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
