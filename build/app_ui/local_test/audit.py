"""Local audit of a built copy of the app. Everything is served from disk; /api is answered with made-up data."""
import asyncio, json, sys, mimetypes, collections
from pathlib import Path
from urllib.parse import urlparse
from playwright.async_api import async_playwright
DIST=Path(sys.argv[1]); OUT=Path(sys.argv[2]); OUT.mkdir(parents=True,exist_ok=True)
AXE=Path(sys.argv[3]).read_text(encoding='utf-8')
ORIGIN='http://localhost:5999'
APP='6a927c5e8ee8ac619e690f90'
def user(role): return {"id":"u-test","email":"test@example.com","full_name":"Test Person","role":"user","app_role":role,"language":"en","policy_accepted":True,"setup_completed":True}
SESS=[{"id":f"s{i}","created_by_id":"u-test","patient_id":"u-test","recording_date":f"2026-12-{10+i:02d}T08:00:00Z","created_date":f"2026-12-{10+i:02d}T08:00:00Z","body_location":l,"mode":"lung","submission_status":"not_sent","duration_seconds":15,"audio_url":""} for i,l in enumerate(["left_upper_anterior","right_upper_anterior","left_lower_anterior"])]
unknown=collections.Counter()
def api(path,method,role):
    if 'public-settings' in path: return {"id":APP,"public_settings":"public_with_login"}
    if path.endswith('/User/me') or path.endswith('/me'): return user(role)
    if '/entities/' in path:
        if path.endswith('/v2/list'): return {'items':[]}
        name=path.split('/entities/')[1].split('/')[0]; unknown[name]+=1
        if name=='PatientProfile': return [{"id":"p1","created_by_id":"u-test","full_name":"Test Person","date_of_birth":"2000-01-01","age":26,"sex":"other","blood_type":"O+","contact_number":"09170000000","setup_completed":True,"medical_history_answers":[],"family_history_answers":[]}]
        if name=='PractitionerProfile': return [{"id":"d1","created_by_id":"u-test","full_name":"Test Practitioner","license_number":"TEST","specialization":"Pulmonology","specialization_types":["respiratory"],"verification_status":"verified","institution":"Test Clinic"}]
        if name in('AuscultationSession','RecordingSession','Session','SoundSession'): return SESS
        return []
    return {}
PUB=['/welcome','/login','/register','/forgot-password','/reset-password?token=x','/policy']
PAT=['/patient','/patient/history','/patient/trends','/patient/profile','/patient/record','/patient/record/heart','/patient/record/quick','/patient/record/device','/settings','/subscription','/onboarding/patient']
PRA=['/practitioner','/practitioner/patients','/practitioner/profile','/onboarding/practitioner']
GROUP=sys.argv[4]
JOBS={'public':[(p,'patient',False) for p in PUB],'patient1':[(p,'patient',True) for p in PAT[:6]],'patient2':[(p,'patient',True) for p in PAT[6:]],'prac':[(p,'clinic_practitioner',True) for p in PRA]}
JOBS=sum(JOBS.values(),[]) if GROUP=='all' else JOBS[GROUP]
FC={}
VARS=[('phone',390,844,'light'),('phone-dark',390,844,'dark'),('desk',1280,850,'light')]
KEY={'/welcome','/login','/register','/patient','/patient/history','/practitioner','/settings'}
import time; T0=time.time(); LIMIT=80
R=OUT/'result_all.json'
res=json.loads(R.read_text(encoding='utf-8')) if R.exists() else []
DONE={(r['path'],r['v']) for r in res}
def put(d):
    res.append(d); DONE.add((d['path'],d['v'])); R.write_text(json.dumps(res),encoding='utf-8')
async def getfont(b,r):
    x=await r.fetch(); return x.status,{'content-type':x.headers.get('content-type',''),'access-control-allow-origin':'*'},await x.body()
async def one(b,sem,path,role,auth,v):
    async with sem:
        if time.time()-T0>LIMIT: return
        name,w,h,theme=v
        ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce',has_touch=w<500,is_mobile=w<500)
        seen=[]
        async def handle(r):
            u=urlparse(r.request.url)
            if r.request.url.startswith(ORIGIN):
                if u.path.startswith('/api'): return await r.fulfill(json=api(u.path,r.request.method,role))
                f=DIST/u.path.lstrip('/')
                if not f.is_file(): f=DIST/'index.html'
                body=f.read_bytes(); seen.append((f.name,len(body)))
                return await r.fulfill(body=body,content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
            if 'fonts.g' in u.netloc: seen.append((u.netloc+u.path[-30:]+'?'+u.query[:60],0))
            if 'fonts.g' in u.netloc:
                if r.request.url not in FC: FC[r.request.url]=asyncio.ensure_future(getfont(b,r))
                st,hd,bd=await FC[r.request.url]; return await r.fulfill(status=st,headers=hd,body=bd)
            return await r.abort()
        await ctx.route('**/*',handle)
        await ctx.add_init_script("localStorage.setItem('resondi_theme','%s');%s"%(theme,"localStorage.setItem('base44_access_token','local-test')" if auth else ""))
        pg=await ctx.new_page(); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
        try:
            await pg.goto(ORIGIN+path); await pg.wait_for_timeout(1500)
            await pg.add_script_tag(content=AXE)
            a=await pg.evaluate("async()=>{const r=await axe.run(document,{resultTypes:['violations']});return r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,60).map(n=>({t:n.target.join(' '),s:(n.any[0]&&n.any[0].message||'').slice(0,160)}))}))}")
            info=await pg.evaluate("()=>({title:document.title,over:document.documentElement.scrollWidth-innerWidth,url:location.pathname,small:[...document.querySelectorAll('body *')].filter(e=>[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&parseFloat(getComputedStyle(e).fontSize)<12&&e.getClientRects().length).length,zoom:[...document.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=range]):not([type=file]),select,textarea')].filter(e=>parseFloat(getComputedStyle(e).fontSize)<16).length})")
            slug=path.strip('/').replace('/','_').split('?')[0]
            await pg.screenshot(path=str(OUT/f"{slug}__{name}.png"),full_page=name!='desk')
            put(dict(path=path,v=name,axe=a,info=info,errs=errs,seen=seen))
        except Exception as e: print('retry later',path,name,str(e)[:90])
        try: await asyncio.wait_for(ctx.close(),5)
        except Exception: pass
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',headless=True,timeout=60000); print('browser ready',round(time.time()-T0),flush=True)
        sem=asyncio.Semaphore(2)
        todo=[(j,v) for v in VARS for j in JOBS if (v[0]=='phone' or j[0] in KEY) and (j[0],v[0]) not in DONE]
        await asyncio.gather(*[one(b,sem,*j,v) for j,v in todo])
        left=[k for k in todo if (k[0][0],k[1][0]) not in DONE]; print('done',len(DONE),'left',len(left),'time',round(time.time()-T0),dict(unknown),flush=True)
        try: await asyncio.wait_for(b.close(),12)
        except Exception as e: print('close:',type(e).__name__)
asyncio.run(main())
