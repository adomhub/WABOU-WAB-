import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    c=await b.new_context(viewport={'width':360,'height':860},device_scale_factor=2,locale='fr-FR',permissions=['microphone'])
    pg=await c.new_page(); await pg.goto('http://localhost:8787/index.html'); await pg.wait_for_timeout(2500)
    await pg.evaluate("document.getElementById('word-modal').classList.add('active')")
    await pg.fill('#wd-ak','Ɛɣɩ'); await pg.fill('#wd-fr','Jour'); await pg.fill('#wd-en','Day')
    await pg.click('#wd-rec'); await pg.wait_for_timeout(2500); await pg.click('#wd-rec'); await pg.wait_for_timeout(800)
    el=await pg.query_selector('#word-modal .modal-box, #word-modal > div')
    await pg.evaluate("document.getElementById('wd-ak').scrollIntoView({block:'start'})")
    await pg.wait_for_timeout(400)
    await pg.screenshot(path='/tmp/form12.png')
    await b.close()
asyncio.run(main())
