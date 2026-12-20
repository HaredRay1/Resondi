"""Uses the built app like a person: keyboard, menus, forms, PDF, big text, dark mode. Fake data only."""
import asyncio,sys,json,re,mimetypes,time
from pathlib import Path
from urllib.parse import urlparse
from playwright.async_api import async_playwright
src=open(Path(__file__).parent/'audit.py',encoding='utf-8').read()
ns={}; exec(src[src.index("def user("):src.index("PUB=")].replace("unknown=collections.Counter()","import collections\nunknown=collections.Counter()").replace("APP","'6a927c5e8ee8ac619e690f90'"),ns)
D=Path(sys.argv[1]); OUT=Path(sys.argv[2]); OUT.mkdir(exist_ok=True); O='http://localhost:5999'; T0=time.time()
def ok(n,c,x=''): print('PASS' if c else 'FAIL',n,x,flush=True)
DONE_S=dict(ns['SESS'][0],submission_status='approved',id='s9')
def reply(p,m,role):
    if '/entities/' in p and not p.endswith('v2/list'):
        n=p.split('/entities/')[1].split('/')[0]
        if n=='AuscultationSession': return [DONE_S]
        if n=='PractitionerReview': return [{"id":"r1","session_id":"s9","patient_id":"u-test","decision":"approved","recommendation_id":"c1","reviewed_at":"2026-12-12T08:00:00Z","created_date":"2026-12-12T08:00:00Z","practitioner_name":"Test","exercise_index":0}]
        if n=='AIRecommendation': return [{"id":"c1","session_id":"s9","patient_id":"u-test","status":"approved","recommendation":"Test text","exercises":[]}]
        if n=='AIAnalysis': return [{"id":"a1","session_id":"s9","classification":"healthy","model_version":"fusion","summary":"Test"}]
        if n=='Notification': return [{"id":"n1","user_id":"u-test","type":"review","title":"t","read":False,"created_date":"2026-12-12T08:00:00Z"}]
    return ns['api'](p,m,role)
async def page(b,theme='light',auth=True,w=390,h=844,lang='en',**k):
    c=await b.new_context(viewport={'width':w,'height':h},accept_downloads=True,**k); c.net=[]
    async def hd(r):
        u=urlparse(r.request.url)
        if u.netloc=='localhost:5999':
            c.net.append(u.path)
            if u.path.startswith('/api'):
                if 'login' in u.path: return await r.fulfill(status=401,json={"message":"Invalid email or password","detail":"Invalid email or password"})
                return await r.fulfill(json=reply(u.path,r.request.method,'patient'))
            f=D/u.path.lstrip('/'); f=f if f.is_file() else D/'index.html'
            return await r.fulfill(body=f.read_bytes(),content_type=mimetypes.guess_type(f.name)[0] or 'text/plain')
        if 'fonts.g' in u.netloc: return await r.continue_()
        await r.abort()
    await c.route('**/*',hd)
    await c.add_init_script(f"localStorage.setItem('resondi_theme','{theme}');"+("localStorage.setItem('base44_access_token','local-test');" if auth else ''))
    p=await c.new_page(); p.errs=[]; p.on('pageerror',lambda e:p.errs.append(str(e)[:150])); return c,p
async def shell(b):
    c,p=await page(b); await p.goto(O+'/patient/history'); await p.wait_for_selector('h1')
    await p.keyboard.press('Tab'); a=await p.evaluate("[document.activeElement.className,document.activeElement.getBoundingClientRect().top]")
    ok('first Tab shows the skip link','skip-link' in a[0] and a[1]>=0,a)
    await p.keyboard.press('Enter'); await p.wait_for_timeout(200); ok('skip link moves to the content',await p.evaluate("document.activeElement.id")=='main')
    ok('PDF code is not fetched with the History screen',not any('jspdf' in n for n in c.net))
    ok('title names the screen',await p.title()=='History | Resondi',await p.title())
    bell=p.locator('header button[aria-expanded]'); ok('bell says how many are unread','1' in (await bell.get_attribute('aria-label')),await bell.get_attribute('aria-label'))
    await bell.click(); await p.wait_for_timeout(400); x=await bell.get_attribute('aria-expanded'); await p.keyboard.press('Escape'); await p.wait_for_timeout(300)
    ok('Escape closes the bell panel',x=='true' and await bell.get_attribute('aria-expanded')=='false' and await p.evaluate("document.activeElement.hasAttribute('aria-expanded')"))
    g=p.get_by_role('button',name=re.compile('^Heart')); await g.click(); ok('history filter reports its state',await g.get_attribute('aria-pressed')=='true'); await p.get_by_role('button',name=re.compile('^All')).click()
    e=p.get_by_role('button',name=re.compile('PDF|Export',re.I))
    if await e.count():
        async with p.expect_download(timeout=15000) as d: await e.first.click()
        f=await (await d.value).path(); bts=Path(f).read_bytes(); ok('PDF export still downloads a PDF',bts[:5]==b'%PDF-',len(bts))
    else: ok('PDF export button found',False)
    await p.get_by_role('link',name='Trends',exact=True).last.click(); await p.wait_for_timeout(900)
    ok('screen change is titled and spoken',await p.title()=='Trends | Resondi' and await p.locator('.sr-only[aria-live]').first.inner_text()=='Trends',await p.title())
    ok('no script errors in the shell',not p.errs,p.errs); await c.close()
async def login(b):
    c,p=await page(b,auth=False); await p.goto(O+'/login'); await p.wait_for_selector('#password')
    await p.get_by_label('Email').fill('a@example.com'); await p.get_by_label('Password',exact=True).fill('not-a-real-one'); await p.keyboard.press('Enter')
    await p.wait_for_selector('#login-error'); ok('failed sign-in is announced and tied to the fields',await p.locator('#password').get_attribute('aria-describedby')=='login-error' and await p.locator('#email').get_attribute('aria-invalid')=='true',(await p.locator('#login-error').inner_text())[:60])
    await p.get_by_role('button',name='Show password').click(); ok('show password works',await p.locator('#password').get_attribute('type')=='text')
    ok('password manager hints',await p.locator('#email').get_attribute('autocomplete')=='username')
    await p.emulate_media(forced_colors='active'); await p.locator('#email').focus(); ok('high-contrast mode has a visible focus ring',(await p.evaluate("getComputedStyle(document.activeElement).outlineStyle"))=='solid')
    await p.emulate_media(forced_colors='none'); await p.goto(O+'/register'); await p.get_by_role('button',name='Get started').click(); await p.locator('#rg-email').fill('nope'); await p.locator('#rg-email').blur(); await p.wait_for_timeout(500)
    ok('wrong email is explained to a screen reader',await p.locator('#rg-email').get_attribute('aria-describedby')=='rg-email-error')
    await p.locator('#rg-email').fill('a@example.com'); await p.keyboard.press('Enter'); await p.wait_for_selector('#rg-password'); await p.wait_for_timeout(700)
    ok('sign-up reaches the password step by keyboard',await p.evaluate("document.activeElement.id")=='rg-password' and await p.locator('input[name=email]').input_value()=='a@example.com')
    await p.locator('#rg-password').fill('longenough1'); await p.locator('#rg-password-again').fill('longenough1'); await p.wait_for_timeout(200); ok('Continue turns on when the passwords match',await p.get_by_role('button',name='Continue').is_enabled())
    ok('no script errors in sign-in and sign-up',not p.errs,p.errs); await c.close()
async def look(b):
    c,p=await page(b,theme='dark'); 
    await c.route('**/assets/index-*.js',lambda r:asyncio.sleep(0) or None) if False else None
    await p.goto(O+'/welcome',wait_until='commit'); await p.wait_for_function("document.body"); s=await p.evaluate("[document.documentElement.className,document.documentElement.style.colorScheme,document.querySelector('meta[name=theme-color]').content,!!document.querySelector('#root')?.children.length]")
    ok('dark theme is set by the page itself','dark' in s[0] and s[1]=='dark' and s[2]=='#160D12',s); await p.wait_for_selector('.rw-btn-primary')
    await p.goto(O+'/patient/history'); await p.wait_for_selector('h1'); t=p.locator('.side-link,.btn-primary').first
    await p.screenshot(path=str(OUT/'dark_history.png')); await c.close()
    c,p=await page(b,auth=False); await p.goto(O+'/welcome'); await p.wait_for_selector('.rw-btn-primary'); await p.evaluate("document.fonts.ready"); await p.wait_for_timeout(600)
    r=await p.evaluate("()=>{const e=document.querySelector('h1');const m=()=>{const r=document.createRange();r.selectNodeContents(e);return [r.getBoundingClientRect().width,e.getBoundingClientRect().height]};const a=m();document.body.style.fontSizeAdjust='none';const b=m();document.body.style.fontSizeAdjust='';return [a,b,document.fonts.check('16px Nunito')]}")
    ok('Nunito itself is the same size as before',r[2] and abs(r[0][0]-r[1][0])<1.5 and r[0][1]==r[1][1],r)
    m=p.locator('.rw-tabs button[aria-pressed=true]'); await p.locator('.rw-card').hover(); a=await m.inner_text(); await p.wait_for_timeout(6000); ok('example card waits while the pointer is on it',a==await m.inner_text()); await p.mouse.move(5,5); await p.wait_for_timeout(5900); ok('and carries on afterwards',a!=await m.inner_text()); await c.close()
async def big(b):
    for path,auth in(('/welcome',False),('/login',False),('/patient/history',True),('/patient',True)):
        c,p=await page(b,auth=auth,w=320,h=640,is_mobile=True,has_touch=True,reduced_motion='reduce')
        await p.goto(O+path); await p.wait_for_selector('h1'); await p.wait_for_timeout(500); q="[parseFloat(getComputedStyle(document.documentElement).fontSize),document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('nav a')].filter(e=>{const r=e.getBoundingClientRect();return e.offsetWidth&&(r.right>innerWidth||r.left<0)}).length]"
        n=await p.evaluate(q); s=await c.new_cdp_session(p); await s.send('Page.enable'); await s.send('Page.setFontSizes',{'fontSizes':{'standard':24,'fixed':20}}); await p.wait_for_timeout(500); g=await p.evaluate(q)
        ok(f'320 px {path}: text follows the phone setting, nothing runs off the side',g[0]>n[0] and n[1]<=0 and g[1]<=0 and n[2]==0 and g[2]==0,[n,g]); await p.screenshot(path=str(OUT/f"big{path.replace('/','_')}.png")); await c.close()
async def main():
    async with async_playwright() as pw:
        b=await pw.chromium.launch(channel='chrome',headless=True,timeout=60000)
        async def run(f):
            try: await asyncio.wait_for(f(b),55)
            except Exception as e: print('STOPPED',f.__name__,type(e).__name__,str(e)[:300],flush=True)
        await asyncio.gather(run(shell),run(login)); await asyncio.gather(run(look),run(big)); print('time',round(time.time()-T0))
        try: await asyncio.wait_for(b.close(),8)
        except Exception: pass
asyncio.run(main())
