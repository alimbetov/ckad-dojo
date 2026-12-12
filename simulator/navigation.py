"""Server-rendered certification navigation; no JS, no change to question content."""
from html import escape
from catalog import spring_seed, TRACKS
import json

NAV_CSS = """
.dojo-brand>a{font-size:20px;font-weight:800;text-decoration:none;color:var(--ink)}
.dojo-nav{display:flex;align-items:center;gap:8px;flex-wrap:wrap;padding:12px 0;margin-bottom:18px;border-bottom:1px solid var(--edge)}
.dojo-nav a{display:inline-flex;align-items:center;padding:10px 14px;border:1px solid var(--edge);border-radius:7px;background:white;text-decoration:none;font-weight:600}
.dojo-nav a[aria-current=page]{background:var(--blue);border-color:var(--blue);color:white}
.dojo-nav .muted{font-size:13px;margin-left:auto}
.dojo-catalog{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin:16px 0}
.dojo-catalog article{background:white;border:1px solid var(--edge);border-radius:12px;padding:20px;min-width:0;overflow-wrap:anywhere}
.dojo-catalog h2{margin:0 0 8px}
.dojo-catalog .bank-count{font-size:30px;font-weight:750;margin:12px 0 4px}
.dojo-catalog .bank-links{display:flex;flex-wrap:wrap;gap:8px;margin-top:16px}
.dojo-catalog .bank-links a{white-space:normal}
@media(max-width:650px){.dojo-catalog{grid-template-columns:1fr}.dojo-nav .muted{margin-left:0;width:100%}.dojo-nav a{font-size:14px;padding:9px 10px}}
"""

def track_links(personal_spring,academy,session):
    if academy:
        java="/" if session and session.track=="ocp-java25" else "/academy"
        spring="/spring" if session and session.track=="spring-professional" else "/academy"
        return java,spring
    return "/", "/spring" if personal_spring else None

def navigation_html(active,personal_spring,academy,session=None,*,motivation=False):
    java,spring=track_links(personal_spring,academy,session)
    entries=[("java",java,"OCP Java 25"),("spring",spring,"Spring Professional"),("catalog","/catalog","Все направления / Catalog")]
    if academy:entries.append(("academy","/academy","Профиль / Track"))
    else:entries.insert(0,("dashboard","/dashboard","Dashboard / Подготовка"))
    if motivation and not academy:entries.append(("motivation","/motivation","Мотивация / Motivation"))
    html='<nav class="dojo-nav" aria-label="Certification navigation">'
    for key,url,label in entries:
        if url is not None:
            current=' aria-current="page"' if key==active else ''
            html+=f'<a href="{escape(url,quote=True)}"{current}>{escape(label)}</a>'
    return html+'<span class="muted">Save answers before switching / Сохраните ответы перед переходом</span></nav>'

def catalog_html(java_count,transfer_count,personal_spring,academy,session=None):
    java,spring=track_links(personal_spring,academy,session)
    root=TRACKS["spring-professional"].directory
    seed_count=len(spring_seed())
    cards=json.loads((root/"sources/obsidian-manifest.json").read_text(encoding="utf-8"))["total"]
    labs=len(json.loads((root/"labs/manifest.json").read_text(encoding="utf-8"))["labs"])
    def link(url,label):
        return f'<a class="btn" href="{escape(url,quote=True)}">{escape(label)}</a>'
    body='<h1>Банки знаний и экзамены / Certification catalog</h1><p>Выберите учебное направление. Прогресс Java и Spring хранится отдельно.</p><div class="dojo-catalog">'
    body+=f'<article><h2>OCP Java SE 25</h2><p class="muted">1Z0-831 · Study bank</p><p class="bank-count">{java_count}</p><p>Основных вопросов + {transfer_count} опубликованных Transfer-заданий</p><div class="bank-links">'+link(java,"Открыть Java")+'</div></article>'
    body+=f'<article><h2>Spring Professional</h2><p class="muted">2V0-72.22 · Учебный черновик</p><p class="bank-count">{seed_count}</p><p>Тестовых вопросов · {cards} карточек · {labs} лабораторий</p><div class="bank-links">'
    if spring:
        body+=link(spring,"Открыть Spring")
        if spring=="/spring":
            body+=link("/spring/library","Карточки знаний")+link("/spring/library/assets/labs","Лаборатории")
    else:body+='<p class="muted">Локальный персональный режим не включён.</p>'
    body+='</div></article>'
    body+='<article><h2>Kubernetes — CKAD / CKA</h2><p>CKAD: стартовая лаборатория. CKA: запланирован.</p><p class="muted">Интерактивный банк ещё не подключён.</p></article>'
    body+='<article><h2>Oracle Database — SQL / PL/SQL</h2><p>Учебная карта и стартовая SQL-лаборатория.</p><p class="muted">Интерактивный банк ещё не подключён.</p></article>'
    return body+'</div><p class="muted">Учебные материалы не являются официальным экзаменом или гарантией сдачи.</p>'
