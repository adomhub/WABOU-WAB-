from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':360,'height':640},device_scale_factor=2,locale='fr-FR')
    pg.goto('http://localhost:8787/index.html'); pg.wait_for_timeout(3000)
    pg.evaluate("window.wbFocusSection('home-common-voice')"); pg.wait_for_timeout(800)
    pg.evaluate("document.querySelector('#home-common-voice').scrollIntoView({block:'start'})"); pg.evaluate("window.scrollBy(0,-80)"); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/dv/s1.jpg',quality=92,type='jpeg')
    pg.evaluate("e=>{e.scrollIntoView({block:'center'});e.style.outline='6px solid #F2C14E';e.style.outlineOffset='4px'}",pg.query_selector('#home-common-voice a.share-card-btn')); pg.wait_for_timeout(400)
    pg.screenshot(path='/tmp/dv/s2.jpg',quality=92,type='jpeg')
    b.close()
