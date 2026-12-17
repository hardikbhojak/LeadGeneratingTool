import re,sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src,encoding='utf-8').read()
# Repair the autopilot skill template bug: its cover header is replaced by a literal "\1" (kicker and h1 lost).
if '\\1<p>' in s and '<header class="cover">' not in s:
    s=s.replace('\\1<p>','<header class="cover">\n  <div class="wrap">\n    <span class="kick">Agentor · agentor.sa · AutoPilot Lead Book</span>\n    <h1>From research to <em>real Saudi prospects</em>.</h1>\n    <p>',1)
    s=s.replace('</p>\\n    <div class="meta">','</p>\n    <div class="meta">',1)
CSS=r'''
:root{
  --ink:#111827;--ink2:#374151;--muted:#6b7280;--faint:#9ca3af;
  --bg:#f8f8f6;--card:#fff;--line:#e5e7eb;--line2:#d1d5db;--soft:#f3f4f6;
  --accent:#1e3a5f;--accent-soft:#eef2f7;
}
*{box-sizing:border-box}
body{margin:0;font-family:Inter,"Segoe UI",system-ui,-apple-system,Roboto,"Helvetica Neue",Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55;font-size:15px;-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1200px;margin:0 auto;padding:0 32px}
/* cover */
.cover{background:#fff;border-top:4px solid var(--accent);border-bottom:1px solid var(--line);padding:48px 0 72px}
.kick{display:inline-block;font-size:11.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);font-weight:600}
.cover h1{font-size:clamp(30px,4vw,44px);line-height:1.15;margin:12px 0 14px;font-weight:700;letter-spacing:-.015em;color:var(--ink)}
.cover h1 em{font-style:normal;color:var(--accent)}
.cover p{max-width:780px;font-size:16px;color:var(--ink2);margin:0}
.meta{margin-top:18px;font-size:12.5px;color:var(--muted);padding-top:14px;border-top:1px solid var(--line);max-width:780px}
/* KPI */
.kpis{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin:-40px 0 0;position:relative;z-index:2;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 1px 2px rgba(17,24,39,.04)}
.kpi{padding:16px 20px}
.kpi+.kpi{border-left:1px solid var(--line)}
.kpi b{display:block;font-size:26px;line-height:1.15;font-weight:600;letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.kpi span{font-size:12px;color:var(--muted)}
.kpi.a b{color:var(--accent)}
h2.sec{font-size:22px;font-weight:600;margin:56px 0 6px;letter-spacing:-.01em;padding-bottom:10px;border-bottom:1px solid var(--line)}
p.sub{color:var(--muted);margin:10px 0 22px;max-width:860px;font-size:14.5px}
/* legend */
.legend{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.leg{background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 16px}
.leg b{display:block;margin-bottom:4px;font-weight:600;font-size:14px}
.leg small{color:var(--muted);font-size:13px}
.leg.A{border-top:3px solid var(--accent)}.leg.B{border-top:3px solid #6b8bb3}.leg.C{border-top:3px solid #9ca3af}.leg.X{border-top:3px solid #d1d5db}
.mods{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
.m{display:inline-flex;align-items:center;font-size:11.5px;font-weight:500;padding:2px 8px;border-radius:4px;color:var(--ink2);background:#fff;border:1px solid var(--line2);white-space:nowrap}
/* industry matrix */
.matrix{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.ind{background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px;cursor:pointer;transition:border-color .15s,box-shadow .15s;position:relative}
.ind:hover{border-color:var(--line2);box-shadow:0 2px 8px rgba(17,24,39,.06)}
.ind.on{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent)}
.ind .e{display:none}
.ind h4{margin:0 52px 4px 0;font-size:14.5px;font-weight:600;line-height:1.3}
.ind .sc{position:absolute;top:14px;right:16px;font-weight:600;font-size:18px;font-variant-numeric:tabular-nums;color:var(--ink)}
.ind .sc small{display:block;font-size:10px;font-weight:500;color:var(--faint);text-align:right}
.ind .bar{height:4px;border-radius:2px;background:var(--soft);margin:12px 0 8px;overflow:hidden}
.ind .bar i{display:block;height:100%;background:var(--accent)}
.ind .ft{display:flex;justify-content:space-between;font-size:12px;color:var(--muted)}
.ind .cls{display:inline-block;font-size:11px;color:var(--muted)}
/* filters */
.filters{position:sticky;top:0;z-index:5;background:rgba(248,248,246,.96);backdrop-filter:blur(6px);padding:14px 0 12px;border-bottom:1px solid var(--line)}
.frow{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.frow+.frow{margin-top:10px}
input[type=search],select{font:inherit;font-size:13.5px;padding:8px 11px;border:1px solid var(--line2);border-radius:6px;background:#fff;color:var(--ink)}
input[type=search]:focus,select:focus{outline:2px solid var(--accent-soft);border-color:var(--accent)}
input[type=search]{flex:1 1 260px}
.chip{font:inherit;font-size:12.5px;font-weight:500;padding:5px 11px;border-radius:6px;border:1px solid var(--line2);background:#fff;color:var(--ink2);cursor:pointer}
.chip:hover{border-color:var(--muted)}
.chip.on{background:var(--accent);color:#fff;border-color:var(--accent)}
.lbl{font-size:11px;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.08em;margin-right:2px}
.btn{font:inherit;font-size:13px;font-weight:500;padding:8px 14px;border-radius:6px;border:1px solid var(--accent);background:var(--accent);color:#fff;cursor:pointer}
.btn.ghost{background:#fff;color:var(--ink);border-color:var(--line2)}
.count{font-size:12.5px;color:var(--muted);margin-left:auto;font-variant-numeric:tabular-nums}
/* leads */
.leads{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:14px;margin:18px 0 10px}
.lc{background:#fff;border:1px solid var(--line);border-radius:8px;padding:18px 20px;display:flex;flex-direction:column;gap:10px}
.lc.X{background:#fafafa}.lc.X h3{color:var(--muted)}
.lc .top{display:flex;justify-content:space-between;gap:12px;align-items:flex-start}
.lc h3{margin:0;font-size:16px;font-weight:600;line-height:1.3}
.lc .sub2{font-size:12.5px;color:var(--muted);margin-top:2px}
.tier{font-size:10.5px;font-weight:600;letter-spacing:.04em;padding:3px 8px;border-radius:4px;white-space:nowrap;text-transform:uppercase;border:1px solid}
.tier.A{background:var(--accent);border-color:var(--accent);color:#fff}
.tier.B{background:var(--accent-soft);border-color:#c7d3e3;color:var(--accent)}
.tier.C{background:var(--soft);border-color:var(--line2);color:var(--ink2)}
.tier.X{background:#fff;border-color:var(--line2);color:var(--faint)}
.tags{display:flex;flex-wrap:wrap;gap:6px}
.t{font-size:11.5px;padding:2px 8px;border-radius:4px;background:var(--soft);color:var(--ink2);font-weight:500}
.hook{font-size:13.5px;color:var(--ink2);border-left:2px solid var(--accent);padding:2px 0 2px 12px}
.hook b{font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);display:block;font-weight:600}
.ct{display:grid;grid-template-columns:76px 1fr;gap:4px 10px;font-size:13px;background:var(--soft);border-radius:6px;padding:10px 12px;font-variant-numeric:tabular-nums}
.ct span{color:var(--muted);font-weight:500}
.ct .na{color:var(--faint);font-style:italic;font-weight:400}
.note{font-size:12.5px;color:var(--muted)}
.lc .foot{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:auto;padding-top:10px;border-top:1px solid var(--line)}
.lc .foot a{font-size:12px;font-weight:500}
/* playbooks */
details.pb{background:#fff;border:1px solid var(--line);border-radius:8px;margin:8px 0;overflow:hidden}
details.pb summary{list-style:none;cursor:pointer;padding:14px 20px;display:flex;align-items:center;gap:12px;font-weight:600;font-size:15px}
details.pb summary::-webkit-details-marker{display:none}
details.pb summary:before{content:"";width:7px;height:7px;border-right:1.5px solid var(--muted);border-bottom:1.5px solid var(--muted);transform:rotate(-45deg);transition:transform .15s;flex:none}
details.pb[open] summary:before{transform:rotate(45deg)}
details.pb summary .sc2{margin-left:auto;font-size:12.5px;color:var(--muted);font-weight:400;font-variant-numeric:tabular-nums}
details.pb[open] summary{border-bottom:1px solid var(--line);background:#fcfcfb}
.pbb{display:grid;grid-template-columns:1fr 1fr;gap:0}
.pbb > div{padding:18px 20px}
.pbb > div+div{border-left:1px solid var(--line)}
.pbb h5{margin:0 0 8px;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.pbb ul{margin:0 0 14px;padding-left:18px;font-size:14px;color:var(--ink2)}
.pbb .tags{margin-bottom:4px}
.msg{background:var(--soft);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:12px 14px;font-size:14px;margin-bottom:12px}
.msg.ar{direction:rtl;text-align:right;font-size:15px}
.offer{background:var(--accent-soft);border-radius:6px;padding:10px 12px;font-size:14px;color:var(--ink2)}
/* plan */
.plan{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.wk{background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px}
.wk b{display:block;font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:var(--accent);font-weight:600}
.wk h4{margin:4px 0 8px;font-weight:600;font-size:15px}
.wk ul{margin:0;padding-left:18px;font-size:13.5px;color:var(--ink2)}
.warn{background:#fff;border:1px solid var(--line);border-left:3px solid var(--ink2);border-radius:8px;padding:16px 20px;font-size:14px;color:var(--ink2);margin-top:16px}
.warn li{margin-bottom:6px}
.src{columns:2;column-gap:32px;font-size:12.5px;color:var(--muted)}
.src li{break-inside:avoid;margin-bottom:5px;word-break:break-word}
footer{margin-top:56px;background:#fff;border-top:1px solid var(--line);color:var(--muted);font-size:12.5px;padding:22px 0}
.empty{padding:40px;text-align:center;color:var(--muted);background:#fff;border-radius:8px;border:1px dashed var(--line2)}
@media(max-width:900px){.wrap{padding:0 18px}.kpis{grid-template-columns:repeat(3,1fr)}.kpi:nth-child(4){border-left:0}.kpi:nth-child(n+4){border-top:1px solid var(--line)}.legend,.plan{grid-template-columns:1fr 1fr}.pbb{grid-template-columns:1fr}.pbb>div+div{border-left:0;border-top:1px solid var(--line)}.src{columns:1}.leads{grid-template-columns:1fr}}
@media print{body{background:#fff}.filters,.btn{display:none}.lc,.ind,.wk{break-inside:avoid}.cover{border-top-color:var(--accent);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
'''
s=re.sub(r'<style>.*?</style>','<style>'+CSS+'</style>',s,count=1,flags=re.S)
head,sep,script=s.partition('<script>')
# strip decorative emoji from static markup
for e in ['🔥 ','🌤 ','🏢 ','⛔ ','💬 ','🎨 ','🎯 ','🛡️ ','📞 ','⬇ ','⚠️ ']:
    head=head.replace(e,'')
head=head.replace('<span class="kick">Agentor · agentor.sa · Lead Book v1</span>','<span class="kick">Agentor · agentor.sa · Lead Book</span>')
# JS display labels only (data objects untouched)
data_end=script.index('const MOD=')
data,ui=script[:data_end],script[data_end:]
rep=[
 ('const MOD={care:"💬 Care",mkt:"🎨 Content",lead:"🎯 Leads",gov:"🛡️ Governance"};','const MOD={care:"Care",mkt:"Content",lead:"Leads",gov:"Governance"};'),
 ('const TN={A:"🔥 A · HOT",B:"🌤 B · WARM",C:"🏢 C · ENTERPRISE",X:"⛔ AVOID"};','const TN={A:"Tier A · Hot",B:"Tier B · Warm",C:"Tier C · Enterprise",X:"Do not contact"};'),
 ('<span>🔥 Tier A','<span>Tier A'),('<span>🌤 Tier B','<span>Tier B'),('<span>🏢 Tier C','<span>Tier C'),('<span>📞 with','<span>with'),
 ('`<option value="${k}">${IND[k].e} ${esc(IND[k].n)}</option>`','`<option value="${k}">${esc(IND[k].n)}</option>`'),
 ('<div class="sub2">${d.e} ${esc(d.n)}','<div class="sub2">${esc(d.n)}'),
 ('<span class="t">📍 ${esc(x.reg)}</span>','<span class="t">${esc(x.reg)}</span>'),
 ('<span style="font-size:24px">${d.e}</span>',''),
 ('${MOD[m]}${i?\'\':\' · lead\'}','${MOD[m]}${i?\'\':\' (lead)\'}'),
 ("MOD[x.m[0]].replace(/^\\S+ /,\"\")","MOD[x.m[0]]"),
 ("MOD[m].replace(/^\\S+ /,\"\")","MOD[m]"),
]
for a,b in rep:
    assert a in ui, a
    ui=ui.replace(a,b)
open(dst,'w',encoding='utf-8').write(head+sep+data+ui)
