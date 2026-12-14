import asyncio
from playwright.async_api import async_playwright
PROV=[{"ak":"ɩ́ɖɩ́kaɖɩ́ nafʋ̀ ɩ́ɣlɩ́, ɩ́ɣlɩ nafʋ ɩ́ɖɩ́kaɖɩ́.","fr":"Le matin n'aime pas la nuit, la nuit n'aime pas le matin.","en":"The morning does not like the night, the night does not like the morning."}]
async def handle(route):
    u=route.request.url
    if 'cdn.jsdelivr.net/npm/@supabase' in u:
        return await route.fulfill(path='/tmp/node_modules/@supabase/supabase-js/dist/umd/supabase.js', content_type='application/javascript')
    if '/rest/v1/proverbes' in u: return await route.fulfill(json=PROV)
    if 'supabase.co' in u: return await route.fulfill(json=[])
    if u.startswith('http://localhost'): return await route.continue_()
    return await route.abort()
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(); c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,locale='fr-FR',timezone_id='Africa/Lome'); await c.route('**/*',handle)
    pg=await c.new_page(); await pg.goto('http://localhost:8787/index.html'); await pg.wait_for_timeout(4000)
    print(await pg.inner_text('#today-word'))
    await pg.screenshot(path='/tmp/accueil14.png'); await b.close()
asyncio.run(main())
