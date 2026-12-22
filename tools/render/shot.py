import asyncio,sys
from playwright.async_api import async_playwright
async def main(names):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5)
        for n in names:
            await pg.goto(f'http://localhost:8766/{n}.html'); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/home/claude/render/out/{n}.png',clip={'x':0,'y':0,'width':1280,'height':720})
        await b.close()
asyncio.run(main(sys.argv[1:]))
