import asyncio, json
from playwright.async_api import async_playwright
P='file:///home/claude/uiux-pc-buddy/lab-05/prototype/'
O='/home/claude/uiux-pc-buddy/lab-05/screens/'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900}, device_scale_factor=1)
        errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.route('**/fonts.g*/**', lambda r: r.abort())
        for scr in ['home','lesson','catalog','detail/r5-7600','glossary','profile']:
            await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#'+scr); await pg.wait_for_timeout(250)
            await pg.screenshot(path=O+'hifi-'+scr.split('/')[0]+'.png', full_page=True)
        # lesson with tooltip
        await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#lesson'); await pg.wait_for_timeout(200)
        await pg.click('#termSocket'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=O+'hifi-lesson-tooltip.png', full_page=True)
        # catalog after add -> snackbar
        await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#catalog'); await pg.wait_for_timeout(200)
        await pg.click('[data-add="r5-7600"]'); await pg.wait_for_timeout(400)
        await pg.screenshot(path=O+'hifi-catalog-snackbar.png')
        # catalog with all items (filter off) shows disabled buttons
        await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#catalog'); await pg.wait_for_timeout(200)
        await pg.click('#chipCompat'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=O+'hifi-catalog-all.png', full_page=True)
        # dialog
        await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#home'); await pg.wait_for_timeout(200)
        await pg.click('[data-dialog="budget"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=O+'hifi-dialog.png')
        # glossary typed
        await pg.goto('about:blank'); await pg.goto(P+'index.html?shot=1#glossary'); await pg.wait_for_timeout(200)
        await pg.click('#q'); await pg.keyboard.type('сокет'); await pg.wait_for_timeout(200)
        await pg.click('[data-term-open="socket"]'); await pg.wait_for_timeout(200)
        await pg.screenshot(path=O+'hifi-glossary-search.png')
        # states
        sp=await b.new_page(viewport={'width':1500,'height':900})
        await sp.route('**/fonts.g*/**', lambda r: r.abort())
        await sp.goto(P+'states.html'); await sp.wait_for_timeout(200)
        await sp.screenshot(path=O+'states-matrix.png', full_page=True)
        print('errors', errs)
        await b.close()
asyncio.run(run())
