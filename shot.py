import sys,time
from playwright.sync_api import sync_playwright
# usage: shot.py <out dir> [page url] <frame> <frame> ...
out=sys.argv[1]; args=sys.argv[2:]
PAGE=args.pop(0) if args and not args[0].isdigit() else 'file:///E:/Page%20Content/reel_che_mun/index.html'
frames=[int(x) for x in args]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.on('console',lambda m:print('C:',m.text)); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto(PAGE); pg.wait_for_timeout(1500)
    print(pg.evaluate("({FT:FT_FRAME,TOTAL,trig:trig.map(x=>Math.round(x*FPS))})"))
    for f in frames:
        t0=time.time(); pg.evaluate(f"frame({f})"); pg.screenshot(path=f'{out}/f_{f}.png'); print(f, round(time.time()-t0,2),'s')
    b.close()
