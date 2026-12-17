from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
from PIL import Image
def snap(key):
 p.wait_for_timeout(400)
 p.screenshot(path='/tmp/ge-'+key+'.jpg',quality=86,timeout=12000)
 im=Image.open('/tmp/ge-'+key+'.jpg')
 im.thumbnail((580,510))
 frames.append(im)
with sync_playwright() as a:
 b=a.chromium.launch(args=['--enable-unsafe-swiftshader'])
 for width,height in [(1440,900),(390,844),(320,640),(820,1024),(1280,720)]:
  frames=[]
  p=b.new_page(viewport={'width':width,'height':height},is_mobile=width<=800,has_touch=width<=800,reduced_motion='no-preference')
  p.on('pageerror',lambda e: print('error',e))
  p.goto(sys.argv[1] if len(sys.argv)>1 else Path('dist/index.html').resolve().as_uri(),wait_until='domcontentloaded')
  p.wait_for_selector('#question',timeout=9000)
  p.wait_for_function('Array.from(document.images).every(i=>i.complete&&i.naturalWidth)',timeout=10000)
  print(width,p.evaluate('''()=>[document.documentElement.scrollWidth,...['#hero','h1','.proof','#question'].map(s=>{let r=document.querySelector(s).getBoundingClientRect();return [r.y,r.height]})]'''),flush=True)
  snap(str(width)+'-hero')
  if width in [1440,390]:
   p.evaluate('window.scrollTo(0,document.querySelector(".proof").getBoundingClientRect().top-90)')
   snap(str(width)+'-between')
   p.locator('#work').evaluate("el=>el.scrollIntoView()")
   snap(str(width)+'-work')
   for i in range(2):
    p.locator('.option').first.click(timeout=7000)
    p.wait_for_timeout(720)
   p.wait_for_timeout(1700)
   snap(str(width)+'-result')
   p.locator('#team').evaluate("el=>el.scrollIntoView()")
   snap(str(width)+'-team')
   p.evaluate('scrollTo(0,document.body.scrollHeight)')
   snap(str(width)+'-end')
   p.locator('#closing a').click(timeout=5000)
   p.wait_for_timeout(1400)
   snap(str(width)+'-book')
  sheet=Image.new('RGB',(sum(f.width for f in frames),max(f.height for f in frames)))
  x=0
  for im in frames:sheet.paste(im,(x,0));x+=im.width
  sheet.save('/tmp/ge-'+str(width)+'.jpg',quality=90)
  p.close()
 b.close()
