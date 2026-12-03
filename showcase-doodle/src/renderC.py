import sys, os, asyncio
from playwright.async_api import async_playwright
FPS=30; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 20.0
only=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        msgs=[]; pg.on('console',lambda m: msgs.append(m.text)); pg.on('pageerror',lambda e: msgs.append('ERR '+str(e)))
        await pg.goto('file://'+os.path.abspath('chars.html'))
        await pg.wait_for_function('window.READY===true',timeout=20000)
        if msgs: print(msgs)
        os.makedirs('framesC',exist_ok=True)
        times = only if only else [i/FPS for i in range(int(DUR*FPS))]
        for i,t in enumerate(times):
            await pg.evaluate(f'setT({t})')
            name = f'framesC/check_{t:05.2f}.jpg' if only else f'framesC/f{i:04d}.jpg'
            await pg.screenshot(path=name,type='jpeg',quality=92)
        await b.close()
asyncio.run(main())
