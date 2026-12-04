import sys,json
sys.path.insert(0,r'C:/Users/chris/Documents/Codex/compliance-web-20261125/python-deps')
from playwright.sync_api import sync_playwright
from pathlib import Path
out=Path(r'C:/Users/chris/Documents/Codex/graf-ux-20261204/review-input/ux-test');out.mkdir(exist_ok=True)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:/Program Files/Google/Chrome/Application/chrome.exe')
 p=b.new_page(viewport={'width':390,'height':900});errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
 p.goto('http://127.0.0.1:8766/widget/index.html',wait_until='domcontentloaded')
 try:p.wait_for_function("document.documentElement.dataset.liveRelease || document.documentElement.classList.contains('ndi-live-failed')",timeout=45000)
 except Exception as e:errors.append(str(e))
 p.screenshot(path=str(out/'mobile-initial.png'))
 (out/'initial.json').write_text(json.dumps({'errors':errors,'body':p.locator('body').inner_text()[:2500]},ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({'errors':errors,'body':p.locator('body').inner_text()[:1300]},ensure_ascii=False))
 b.close()
