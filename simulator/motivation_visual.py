"""Fixed presentation data; no changes to study policy."""
from html import escape
BADGES = {
  "DAY_1": [
    "1",
    "M20 34l8-10 8 4-7 10-9-4 M35 47l8-10 8 4-7 10-9-4"
  ],
  "DAY_7": [
    "7",
    "M17 22h38v32H17z M17 31h38 M26 18v9 M46 18v9 M27 42l6 6 13-13"
  ],
  "DAY_30": [
    "30",
    "M17 22h38v32H17z M17 31h38 M26 18v9 M46 18v9 M25 40h7 M40 40h7 M25 48h7 M40 48h7"
  ],
  "STREAK_7": [
    "7",
    "M36 15c-1 10 12 15 12 28a12 12 0 0 1-24 0c0-8 7-13 12-28z M36 37l-5 9 5 5 5-5z"
  ],
  "COVERAGE_100": [
    "100",
    "M19 22h16v30H19z M37 22h16v30H37z M24 29h6 M42 29h6"
  ],
  "COVERAGE_250": [
    "250",
    "M17 28l19-10 19 10-19 10z M17 38l19 10 19-10 M17 48l19 10 19-10"
  ],
  "COVERAGE_500": [
    "500",
    "M18 20h9v32h-9z M31 20h10v32H31z M45 20l9 2-5 30-9-2z"
  ],
  "COVERAGE_1000": [
    "1K",
    "M36 17a19 19 0 1 0 0 38 19 19 0 0 0 0-38z M17 36h38 M36 17c-13 10-13 28 0 38 M36 17c13 10 13 28 0 38"
  ],
  "FRESH_10": [
    "10",
    "M23 31a8 8 0 0 1 9-10 7 7 0 0 1 12 5 8 8 0 0 1 5 13 9 9 0 0 1-13 10 9 9 0 0 1-13-10z M36 22v27 M27 32l9 5 9-5"
  ],
  "FRESH_50": [
    "50",
    "M20 35a16 16 0 1 1 5 12 M20 24v12h12 M36 25v12l8 5"
  ],
  "FRESH_100": [
    "100",
    "M18 31l9-12h18l9 12-18 24z M18 31h36 M27 19l9 36 9-36"
  ],
  "RECOVERY_20": [
    "20",
    "M36 17l17 8v13c0 10-8 16-17 21-9-5-17-11-17-21V25z M27 37l7 7 12-15"
  ],
  "PAIR_10": [
    "10",
    "M21 20v30 M51 20v30 M21 30c15 0 14 12 30 12 M17 20h8 M47 20h8 M17 50h8 M47 50h8"
  ],
  "PAIR_25": [
    "25",
    "M17 27h35l-8-8 M52 45H17l8 8 M52 27l-8 8 M17 45l8-8"
  ],
  "J05_COVERAGE": [
    "J05",
    "M29 21L16 36l13 15 M43 21l13 15-13 15 M39 20l-6 32"
  ],
  "J06_COVERAGE": [
    "J06",
    "M18 22h36L41 37v14l-10 4V37z M26 28h20"
  ],
  "J09_COVERAGE": [
    "J09",
    "M24 24h24v24H24z M30 30h12v12H30z M29 17v7 M43 17v7 M29 48v7 M43 48v7 M17 29h7 M17 43h7 M48 29h7 M48 43h7"
  ]
}
BOSSES = {
  "GENERICS": [
    "J05",
    "M28 21L15 36l13 15 M44 21l13 15-13 15 M40 19l-8 34"
  ],
  "STREAMS": [
    "J06",
    "M16 23h12l8 13 8-13h12 M16 49h12l8-13 8 13h12 M36 18v36"
  ],
  "CONCURRENCY": [
    "J09",
    "M23 24h26v24H23z M29 30h14v12H29z M28 16v8 M44 16v8 M28 48v8 M44 48v8 M15 28h8 M15 44h8 M49 28h8 M49 44h8"
  ],
  "JAVA_FINAL": [
    "JAVA",
    "M18 19l35 35 M54 19L19 54 M16 43l13 13 M43 56l13-13 M36 16l4 9-4 9-4-9z"
  ]
}

def h(value):
    return escape(str(value),quote=True)

def emblem(code, *, boss=False):
    label,path=(BOSSES if boss else BADGES)[code]
    klass="mot-boss-emblem" if boss else "mot-medal"
    return (
        '<span class="'+klass+'" aria-hidden="true">'
        '<svg viewBox="0 0 72 84" focusable="false" data-emblem="'+h(code)+'">'
        '<path d="M36 3L66 20v32L36 70 6 52V20z" fill="currentColor" fill-opacity=".09" stroke="currentColor" stroke-width="2"/>'
        '<path d="'+path+'" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="15" y="64" width="42" height="17" rx="5" fill="currentColor"/>'
        '<text x="36" y="76" text-anchor="middle" font-size="10" font-weight="700" fill="var(--emblem-label,#fff)">'+h(label)+'</text></svg></span>'
    )

def header(xp,activity,awards):
    return (
        '<aside id="motivation-global-header" aria-label="Учебный прогресс">'
        '<a href="/motivation" class="mot-head-brand">Мой прогресс</a>'
        '<a href="/motivation#career-rank"><small>Ранг</small><strong>'+h(awards["rank"]["title"])+'</strong></a>'
        '<a href="/motivation#knowledge-xp"><small>XP</small><strong data-header-xp>'+h(xp["balance"])+'</strong></a>'
        '<a href="/motivation#training-activity"><small>Серия</small><strong>'+h(activity["current_streak"])+' дн.</strong></a>'
        '<a href="/motivation#achievement-gallery"><small>Награды</small><strong>'+h(awards["earned"])+'/'+h(awards["total"])+'</strong></a>'
        '</aside>'
    )

VISUAL_CSS = """
#motivation-global-header{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin:8px 0 14px;padding:8px;border:1px solid var(--edge);border-radius:12px;background:var(--surface,#fff)}
#motivation-global-header a{display:block;min-width:0;flex:1 1 105px;padding:5px 8px;border-radius:7px;text-decoration:none;color:var(--ink);overflow-wrap:anywhere}
#motivation-global-header .mot-head-brand{font-weight:750;color:var(--link,#245b9e)}
#motivation-global-header small{display:block;color:var(--subtle);font-size:11px}
#motivation-global-header strong{display:block;font-size:14px;font-variant-numeric:tabular-nums}
#motivation-global-header a:hover{background:var(--surface-alt,#edf1f7)}
.mot-medal,.mot-boss-emblem{display:block;border:0;background:none!important;border-radius:0;width:66px;height:77px;color:#4338ca;--emblem-label:#fff}
[data-state=LOCKED] .mot-medal{color:#64748b;border:0}
[data-state=HISTORICAL] .mot-medal{color:#a16207;border:0}
[data-state=CURRENT] .mot-medal{color:#15803d;border:0}
.mot-medal svg,.mot-boss-emblem svg{width:100%;height:100%;display:block}
.mot-boss-emblem{width:90px;height:105px;margin:0 auto 12px;color:#4338ca}
[data-boss=STREAMS] .mot-boss-emblem{color:#087e8b}
[data-boss=CONCURRENCY] .mot-boss-emblem{color:#9333ea}
[data-boss=JAVA_FINAL] .mot-boss-emblem{color:#a16207}
[data-boss] h2{text-align:center}
[data-boss] form button{width:100%;margin:4px 0}
#dojo-theme-control{display:inline-flex;align-items:center;gap:7px;font-size:13px}
#dojo-theme-control select{min-height:36px}
@media(max-width:450px){#motivation-global-header a{flex:1 1 40%;padding:5px}#motivation-global-header .mot-head-brand{flex-basis:100%}}
"""
DARK = """
{root}{color-scheme:dark;--ink:#e5edf8;--subtle:#afbed4;--edge:#42516a;--blue:#245b9e;--surface:#1b2639;--surface-alt:#26354b;--link:#a9ceff}
{root} body{background:#101827;color:var(--ink)}
{root} section,{root} .dojo-quick,{root} .dojo-nav a:not([aria-current=page]),{root} .dojo-catalog article,{root} .answer-review>details,{root} .filters a:not([aria-current=page]),{root} .review-tools button:not([aria-pressed=true]){background:var(--surface);color:var(--ink);border-color:var(--edge)}
{root} select,{root} input:not([type=checkbox]):not([type=radio]),{root} textarea{background:var(--surface-alt);color:var(--ink);border-color:var(--edge)}
{root} a:not(.btn):not(.zone-card):not(.heat-cell):not([aria-current=page]){color:var(--link)}
{root} .muted,{root} .translation-note,{root} .study-ru,{root} .explanation h4,{root} .review-status.unanswered{color:var(--subtle)}
{root} .exam-header{background:#101827;border-color:var(--edge)}
{root} td,{root} th,{root} details,{root} label.option{border-color:var(--edge)}
{root} label.option:has(input:checked){background:#253e60;border-color:#8dbbff}
{root} .warn{background:#402e15;color:#ffe3a3;border-color:#98712b}
{root} .ok,{root} .review-status.complete,{root} .dojo-result-metrics .metric-correct strong,{root} .review-legend .legend-correct{color:#86efac}
{root} .bad,{root} .exam-clock.urgent,{root} .dojo-result-metrics .metric-wrong strong,{root} .review-legend .legend-wrong{color:#fda4af}
{root} .review-status.partial{color:#a9ceff}
{root} .review-option[data-correct=true]{background:#163d2c;color:#bbf7d0;border-color:#4d9b6b}
{root} .review-option[data-correct=false]{background:#422431;color:#fecdd3;border-color:#ad596d}
{root} .review-option .study-ru{color:inherit}
{root} pre,{root} .code-frame,{root} .code-frame pre,{root} .inline-code{background:#111b2c;color:#e2e8f0;border-color:var(--edge)}
{root} .code-label{background:#243146;color:#c1cce0;border-color:var(--edge)}
{root} .code-line::before{color:#a3b3cc;border-color:var(--edge)}
{root} .tok-kw{color:#a5b4fc}
{root} .tok-string{color:#86efac}
{root} .tok-number{color:#93c5fd}
{root} .tok-comment{color:#b5c3d4}
{root} .tok-attr{color:#fcd34d}
{root} .cert-design{--cert-bg:#101827;--cert-panel:#1e293b;--cert-ink:#f1f5f9;--cert-muted:#b8c6da;--cert-edge:#46566d;--cert-accent:#a9ceff;--cert-track:#3b4a60;--cert-coverage:#bca7ff}
{root} .cert-design section{background:var(--cert-panel);border-color:var(--cert-edge)}
{root} .mot-ux{--mot-bg:#121b2c;--mot-card:#1e293b;--mot-ink:#f1f5f9;--mot-muted:#c0cce0;--mot-border:#43516b;--mot-accent:#c4b5fd;--mot-track:#334155;--mot-good:#86efac;--mot-warn:#fcd34d;background:var(--mot-bg);color:var(--mot-ink);border-color:var(--mot-border)}
{root} .mot-medal,{root} .mot-boss-emblem{color:#c4b5fd;--emblem-label:#172033}
{root} [data-state=LOCKED] .mot-medal{color:#a3b3cc}
{root} [data-state=CURRENT] .mot-medal{color:#86efac}
{root} [data-state=HISTORICAL] .mot-medal{color:#fcd34d}
{root} [data-boss=STREAMS] .mot-boss-emblem{color:#67e8f9}
{root} [data-boss=CONCURRENCY] .mot-boss-emblem{color:#d8b4fe}
{root} [data-boss=JAVA_FINAL] .mot-boss-emblem{color:#fcd34d}
"""
THEME_CSS = DARK.replace("{root}",'html[data-dojo-theme="dark"]') + '@media(prefers-color-scheme:dark){' + DARK.replace("{root}",'html:not([data-dojo-theme])') + '}'
THEME_CONTROL = '<label id="dojo-theme-control" hidden>Тема / Theme <select id="dojo-theme"><option value="system">Системная</option><option value="light">Светлая</option><option value="dark">Тёмная</option></select></label>'
THEME_BOOT = """<script>
(()=>{try{const t=localStorage.getItem('dojo-theme-v1');if(t==='light'||t==='dark')document.documentElement.dataset.dojoTheme=t;}catch(e){}})();
</script>"""
THEME_SCRIPT = """<script>
(()=>{
 const root=document.documentElement,select=document.getElementById('dojo-theme');
 const mq=window.matchMedia('(prefers-color-scheme: dark)');
 let value=root.dataset.dojoTheme||'system';
 function apply(){
   if(value==='system')delete root.dataset.dojoTheme;else root.dataset.dojoTheme=value;
   const actual=value==='system'?(mq.matches?'dark':'light'):value;
   if(select)select.value=value;
   document.querySelectorAll('.cert-design').forEach(el=>el.dataset.theme=actual);
 }
 if(select){document.getElementById('dojo-theme-control').hidden=false;select.addEventListener('change',()=>{value=select.value;try{localStorage.setItem('dojo-theme-v1',value);}catch(e){}apply();});}
 if(mq.addEventListener)mq.addEventListener('change',apply);
 apply();
})();
</script>"""

THEME_CSS += """
/* R12 visual polish: real server-rendered dashboard, no external fonts/assets. */
#motivation-command-center{padding:clamp(12px,2vw,20px);border-radius:24px}
.mot-hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(140px,220px);align-items:center;gap:18px;border-radius:20px;padding:clamp(18px,3vw,32px);background:#172554;background-image:radial-gradient(ellipse at 95% 10%,#5330a8 0%,transparent 55%),linear-gradient(120deg,#14295e,#24357f 60%,#35226b);color:#fff;position:relative;overflow:hidden}
.mot-hero-copy{min-width:0}
#motivation-command-center .mot-hero h2{font-size:clamp(24px,3vw,38px);line-height:1.15;color:white;max-width:680px;margin:10px 0}
.mot-hero .mot-eyebrow{font-size:11px;font-weight:750;letter-spacing:.12em;color:#c7d2fe}
.mot-hero .mot-hero-note{color:#e0e7ff;font-size:15px}
.mot-hero-actions{display:flex;align-items:center;flex-wrap:wrap;gap:10px;margin-top:18px}
#motivation-command-center .mot-hero .mot-primary{background:#67e8f9;color:#083344;font-weight:800;padding:12px 18px;border-radius:12px}
#motivation-command-center .mot-hero .mot-hero-secondary{color:#fff;border:1px solid #a5b4fc;padding:10px 14px;border-radius:12px;text-decoration:none}
.mot-hero-coverage{display:flex;flex-direction:column;align-items:center;text-align:center;gap:2px;min-width:0;color:#fff}
.mot-orbit{width:min(100%,130px);height:auto;display:block}
.mot-hero-coverage span,.mot-hero-coverage small{color:#dbeafe;font-size:12px}
.mot-hero-coverage small{font-size:10px}
.mot-glyph{width:25px;height:25px;display:block}
.mot-kpis{grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:14px 0}
.mot-kpis .mot-metric{border-radius:16px;border-top:4px solid var(--kpi,#6366f1);padding:14px}
.mot-kpi-icon{display:grid;place-items:center;width:42px;height:42px;border-radius:13px;color:var(--icon-ink,#4338ca);background:var(--icon-bg,#e0e7ff);margin-bottom:8px}
[data-kpi=XP],[data-tile=XP]{--kpi:#f59e0b;--icon-ink:#92400e;--icon-bg:#fef3c7}
[data-kpi=RANK],[data-tile=MAP]{--kpi:#6366f1;--icon-ink:#4338ca;--icon-bg:#e0e7ff}
[data-kpi=STREAK],[data-tile=FIX]{--kpi:#f97316;--icon-ink:#9a3412;--icon-bg:#ffedd5}
[data-kpi=AWD],[data-tile=AWD]{--kpi:#10b981;--icon-ink:#166534;--icon-bg:#dcfce7}
[data-tile=BOSS]{--kpi:#a855f7;--icon-ink:#7e22ce;--icon-bg:#f3e8ff}
[data-tile=CAL]{--kpi:#06b6d4;--icon-ink:#155e75;--icon-bg:#cffafe}
.mot-tiles{grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.mot-tiles .mot-tile{border-radius:16px;padding:14px;border-left:4px solid var(--kpi,#6366f1)}
.mot-tile .mot-mark{width:44px;height:44px;background:var(--icon-bg,#e0e7ff);color:var(--icon-ink,#4338ca);border-radius:13px}
.mot-tile:hover{box-shadow:0 4px 18px #4338ca26}
#motivation-command-center .mot-section-title{margin:18px 0 8px;font-size:19px}
.mot-mission-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.mot-mission-grid .mot-goal{margin:0;border-radius:14px;min-width:0;border-top:3px solid #6366f1}
.mot-mission-grid [data-mission=REVIEW]{border-top-color:#06b6d4}
.mot-mission-grid [data-mission=TRANSFER]{border-top-color:#10b981}
#achievement-gallery article{border:1px solid var(--edge)!important;border-radius:16px!important;padding:16px!important}
#achievement-gallery article[data-state=CURRENT]{border-top:4px solid #16a34a!important}
#achievement-gallery article[data-state=HISTORICAL]{border-top:4px solid #d97706!important}
#achievement-gallery article[data-state=LOCKED]{border-top:4px solid #94a3b8!important}
#boss-arena [data-boss]{border-top:5px solid #6366f1;border-radius:20px}
#boss-arena [data-boss=STREAMS]{border-top-color:#0891b2}
#boss-arena [data-boss=CONCURRENCY]{border-top-color:#a855f7}
#boss-arena [data-boss=JAVA_FINAL]{border-top-color:#d97706}
#motivation-result{border-top:6px solid #16a34a;border-radius:20px}
@media(max-width:760px){.mot-kpis,.mot-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.mot-mission-grid{grid-template-columns:1fr}.mot-hero{grid-template-columns:minmax(0,1fr) minmax(100px,140px);gap:10px}}
@media(max-width:460px){.mot-hero{grid-template-columns:1fr;padding:18px}.mot-hero-coverage{display:grid;grid-template-columns:80px 1fr;text-align:left;column-gap:12px}.mot-orbit{width:80px;grid-row:span 3}.mot-hero-actions{margin-top:12px}.mot-kpis .mot-metric,.mot-tiles .mot-tile{padding:10px}.mot-kpis .mot-metric strong{font-size:19px}}
"""
