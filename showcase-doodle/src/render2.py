import os, asyncio, math
from playwright.async_api import async_playwright
from timemap import to_orig, TOTAL
FPS=30
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file://'+os.path.abspath('index.html'))
        await pg.wait_for_function('window.READY===true',timeout=20000)
        os.makedirs('frames2',exist_ok=True)
        n=math.ceil(TOTAL*FPS)
        for i in range(int(os.environ.get("START","0")),n):
            t=i/FPS
            await pg.evaluate(f'setT({to_orig(t)},{t})')
            await pg.screenshot(path=f'frames2/f{i:04d}.jpg',type='jpeg',quality=92)
        await b.close()
    print('frames',n,'total',TOTAL)
asyncio.run(main())
