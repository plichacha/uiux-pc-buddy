import asyncio, json
from playwright.async_api import async_playwright
P='file:///home/claude/uiux-pc-buddy/lab-05/prototype/index.html'
R='el => { const r = el.getBoundingClientRect(); return {x:r.x, y:r.y, w:r.width, h:r.height}; }'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900})
        await pg.route('**/fonts.g*/**', lambda r: r.abort())
        out={}
        await pg.goto(P+'#home'); await pg.wait_for_timeout(200)
        out['btnPick']=await pg.eval_on_selector('#btnPick', R)
        out['btnContinue']=await pg.eval_on_selector('#btnContinue', R)
        out['navGlossary']=await pg.eval_on_selector('[data-nav="glossary"]', R)
        out['navBuild']=await pg.eval_on_selector('[data-nav="catalog"]', R)
        await pg.goto('about:blank'); await pg.goto(P+'#catalog'); await pg.wait_for_timeout(200)
        out['addFirst']=await pg.eval_on_selector('[data-add="r5-7600"]', R)
        out['chipCompat']=await pg.eval_on_selector('#chipCompat', R)
        await pg.goto('about:blank'); await pg.goto(P+'#lesson'); await pg.wait_for_timeout(200)
        out['termSocket']=await pg.eval_on_selector('#termSocket', R)
        out['termSocketText']=await pg.evaluate('''() => { const el=document.getElementById('termSocket'); const range=document.createRange(); range.selectNodeContents(el); const r=range.getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; }''')
        out['lessonNext']=await pg.eval_on_selector('#lesson .btn-filled', R)
        await pg.goto('about:blank'); await pg.goto(P+'#glossary'); await pg.wait_for_timeout(200)
        out['search']=await pg.eval_on_selector('#q', R)
        print(json.dumps(out, indent=0))
        await b.close()
asyncio.run(run())
