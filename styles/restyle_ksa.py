"""Lead Book -> style_3_ksa. Usage: python3 -I restyle_ksa.py in.html out.html [YYYY-MM-DD]
Accepts a style_1 (colorful) or style_2 (professional) Lead Book. Data is untouched."""
import re,sys,os,subprocess,tempfile,datetime
src,dst=sys.argv[1],sys.argv[2]
d=sys.argv[3] if len(sys.argv)>3 else datetime.date.today().isoformat()
s=open(src,encoding='utf-8').read()
if '--accent:#1e3a5f' not in s:  # not yet professional: apply style_2 first
    here=os.path.dirname(os.path.abspath(__file__))
    tmp=tempfile.mktemp(suffix='.html')
    subprocess.run([sys.executable,'-I',os.path.join(here,'restyle_style2.py'),src,tmp],check=True)
    s=open(tmp,encoding='utf-8').read();os.remove(tmp)
STAR="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='56' height='56' viewBox='0 0 56 56'%3E%3Cg fill='none' stroke='%230b5d3b' stroke-width='1' opacity='.09'%3E%3Crect x='16' y='16' width='24' height='24'/%3E%3Crect x='16' y='16' width='24' height='24' transform='rotate(45 28 28)'/%3E%3Ccircle cx='28' cy='28' r='5'/%3E%3C/g%3E%3C/svg%3E"
CSS=r'''
/* ---- style_3_ksa overrides ---- */
:root{--ink:#14201a;--ink2:#36423b;--muted:#68736c;--faint:#9aa39d;--bg:#f7f5ef;--line:#e4e0d5;--line2:#d3cec0;--soft:#f2efe7;
  --accent:#0b5d3b;--accent-soft:#e9f2ed;--gold:#a8844c;--gold-soft:#f6efe2}
body{font-family:Inter,"IBM Plex Sans Arabic","Segoe UI",system-ui,-apple-system,Roboto,Arial,sans-serif}
[lang=ar],.ar,.msg.ar{font-family:"IBM Plex Sans Arabic","Segoe UI","Noto Naskh Arabic",Tahoma,sans-serif}
.cover{border-top:0;position:relative;background:#fff url("%STAR%") repeat;background-size:56px}
.cover:before{content:"";position:absolute;left:0;right:0;top:0;height:5px;background:linear-gradient(90deg,var(--accent) 0 82%,var(--gold) 82% 100%)}
.cover .wrap{position:relative}
.cover .wrap:after{content:"";position:absolute;inset:-48px -20px -72px;background:linear-gradient(90deg,#fff 0 55%,rgba(255,255,255,.75));z-index:-1}
.cover{isolation:isolate}
.coverrow{display:flex;justify-content:space-between;align-items:flex-start;gap:24px}
.cover h1.ar{font-size:clamp(22px,2.6vw,30px);font-weight:600;color:var(--accent);margin:0 0 4px;direction:rtl;text-align:right;letter-spacing:0;line-height:1.4}
.arside{flex:none;text-align:right;direction:rtl;padding-top:2px}
.arside small{display:block;font-size:13px;color:var(--muted)}
.ksa-badge{display:inline-flex;gap:8px;align-items:center;margin-top:10px;font-size:11.5px;color:var(--ink2);border:1px solid var(--line2);border-radius:4px;padding:3px 9px;background:#fff;direction:ltr}
.ksa-badge i{width:8px;height:8px;border-radius:50%;background:var(--accent);display:inline-block}
.meta b{color:var(--ink2);font-weight:500}
h2.sec{display:flex;justify-content:space-between;align-items:baseline;gap:16px;border-bottom:1px solid var(--line);position:relative}
h2.sec:after{content:"";position:absolute;left:0;bottom:-1px;width:56px;height:2px;background:var(--gold)}
h2.sec .ar{font-size:17px;font-weight:500;color:var(--accent);direction:rtl}
.leg.A{border-top-color:var(--accent)}.leg.B{border-top-color:#5f9479}.leg.C{border-top-color:var(--gold)}.leg.X{border-top-color:#cfcabd}
.tier.B{border-color:#c4dacd}
.tier.C{background:var(--gold-soft);border-color:#e3d3b4;color:#7a5f33}
.wk b{color:var(--gold)}
.ct div{direction:ltr;unicode-bidi:plaintext}
.warn{border-left-color:var(--gold)}
footer{border-top:3px solid var(--accent)}
footer .wrap{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap}
footer .ar{direction:rtl}
@media(max-width:900px){.coverrow{flex-direction:column}.arside{text-align:left;direction:ltr}.cover h1.ar{text-align:left}h2.sec{flex-wrap:wrap}}
'''.replace('%STAR%',STAR)
s=s.replace('</style>',CSS+'</style>',1)
s=s.replace('<html lang="en">','<html lang="en" dir="ltr">',1)
s=s.replace('<meta name="viewport"','<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n<meta name="viewport"',1)
# cover: Arabic title block + KSA badge with Hijri date
s,n=re.subn(r'(<header class="cover">\s*<div class="wrap">\s*)(<span class="kick">.*?</span>)',
 r'\1<div class="coverrow"><div>\2</div><div class="arside" lang="ar"><h1 class="ar">دليل العملاء المحتملين</h1><small>المملكة العربية السعودية · أجنتور</small></div></div>',s,count=1,flags=re.S)
assert n==1,'cover'
s,n=re.subn(r'(<div class="meta">.*?)(</div>)',r'\1<br><span class="ksa-badge"><i></i>Kingdom of Saudi Arabia · Riyadh time (AST, UTC+3) · <span id="hijri" data-d="'+d+r'"></span></span>\2',s,count=1,flags=re.S)
assert n==1,'meta'
AR=[('How the leads are classified','منهجية التصنيف'),('industr','القطاعات المستهدفة'),('Prospect list','قائمة العملاء المحتملين'),
    ('Industry playbooks','أدلة القطاعات'),('outreach plan','خطة التواصل'),('Sources','المصادر')]
def h2(m):
    t=m.group(2)
    for k,a in AR:
        if k.lower() in t.lower(): return f'{m.group(1)}<span>{t}</span><span class="ar" lang="ar">{a}</span></h2>'
    return m.group(0)
s=re.sub(r'(<h2 class="sec"[^>]*>)(.*?)</h2>',h2,s)
s=s.replace('<b>Compliance and good practice before outreach</b>','<b>Compliance and good practice before outreach · <span lang="ar">الامتثال قبل التواصل</span></b>',1)
s,n=re.subn(r'<footer><div class="wrap">(.*?)</div></footer>',r'<footer><div class="wrap"><div>\1</div><div class="ar" lang="ar">أجنتور · صُنع للسوق السعودي</div></div></footer>',s,count=1,flags=re.S)
assert n==1,'footer'
JS='''
(function(){const h=document.getElementById("hijri");if(!h)return;const d=new Date(h.dataset.d+"T12:00:00+03:00");
try{h.textContent=new Intl.DateTimeFormat("en-u-ca-islamic-umalqura",{day:"numeric",month:"long",year:"numeric"}).format(d)}catch(e){h.textContent=h.dataset.d}})();
'''
s=s.replace('drawMatrix();render();\n</script>','drawMatrix();render();\n'+JS+'</script>',1)
assert 'umalqura' in s,'js'
open(dst,'w',encoding='utf-8').write(s)
