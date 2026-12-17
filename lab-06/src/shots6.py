import asyncio
from playwright.async_api import async_playwright
P='file:///home/claude/uiux-pc-buddy/lab-06/library/index.html'
O='/home/claude/uiux-pc-buddy/lab-06/screens/'
async def run():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
        await pg.route('**/fonts.g*/**', lambda r: r.abort())
        await pg.goto(P); await pg.wait_for_timeout(300)
        await pg.screenshot(path=O+'library-full.png', full_page=True)
        for sid in ['tokens','button','others','autolayout','i18n']:
            el=await pg.query_selector('#'+sid); await el.screenshot(path=O+f'library-{sid}.png')
        print(errs); await b.close()
asyncio.run(run())
