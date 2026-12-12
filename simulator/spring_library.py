"""Read-only offline Spring study library; source cards are not exam questions."""
import json
from html import escape
from pathlib import Path
from urllib.parse import quote
from catalog import TRACKS
from spring_canvas import CanvasLibrary

ROOT=TRACKS["spring-professional"].directory
PREFIX="/spring/library"

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def paragraph(value):
    return '<pre style="white-space:pre-wrap;overflow-wrap:anywhere">'+escape(value)+'</pre>'

def link(href,label):
    return '<a href="'+escape(href,quote=True)+'">'+escape(label)+'</a>'

FIELDS=(
    ("answer_source","Answer / Ответ"),
    ("explanation_source","Explanation / Пояснение"),
    ("exam_trap_source","Exam Trap / Типичная ошибка"),
    ("example_source","Example / Пример"),
    ("memory_hook_source","Memory Hook / Правило запоминания"),
    ("transfer_source","Transfer / Применение"),
)

class SpringLibrary:
    def __init__(self):
        self.manifest=read(ROOT/"sources/obsidian-manifest.json")
        self.assets=read(ROOT/"sources/obsidian-assets.json")
        self.canvas=CanvasLibrary(ROOT,self.assets)
        self.labs={l['id']:l for l in read(ROOT/'labs/manifest.json')['labs']}
        self.batches={}
        self.cards={}
        for batch in self.manifest["batches"]:
            name=batch["batch"]
            d=read(ROOT/"knowledge"/(name+".json"))
            if d["status"]!="SOURCE_NORMALIZED_NOT_EXAM" or [c["id"] for c in d["cards"]]!=batch["card_ids"]:
                raise ValueError("Library inventory mismatch")
            self.batches[name]=d
            for c in d["cards"]:
                if c["id"] in self.cards:raise ValueError("Duplicate card")
                self.cards[c["id"]]=(name,c)
        if len(self.cards)!=self.manifest["total"]:raise ValueError("Library total mismatch")
    def source(self,path):
        return "https://github.com/alimbetov/obsidian/blob/"+self.assets["commit"]+"/"+quote(path,safe="/")
    def render(self,path):
        body='<p>'+link("/spring","Spring home")+' · '+link(PREFIX,"Knowledge Library")+'</p><h1>Spring Knowledge Library / Библиотека знаний</h1><p>Исходные карточки для активного воспроизведения. Пояснения сохранены на языке источника; не квалифицированный экзаменационный банк.</p>'
        if path==PREFIX:
            body+='<h2>413 study cards / Учебные карточки</h2>'
            for name,d in self.batches.items():
                body+='<p>'+link(PREFIX+"/batch/"+name,name)+' — '+str(len(d["cards"]))+'</p>'
            body+='<h2>Source resources / Дополнительные материалы</h2>'
            for k,label in (("maps","Visual maps / Карты"),("labs","Labs / Лаборатории"),("theory","Theory / Теория"),("production_cases","Production cases")):
                body+='<p>'+link(PREFIX+"/assets/"+k,label)+'</p>'
            return body
        parts=path.removeprefix(PREFIX+"/").split("/")
        if len(parts)!=2:raise KeyError(path)
        kind,key=parts
        if kind=="batch":
            d=self.batches[key]
            body+='<h2>'+escape(key)+'</h2>'
            for c in d["cards"]:
                body+='<p>'+link(PREFIX+"/card/"+c["id"],c["id"]+" — "+c["question_en"])+'</p>'
            return body
        if kind=="card":
            name,c=self.cards[key]
            body+='<p>'+link(PREFIX+"/batch/"+name,"Back to batch")+'</p><h2>'+escape(key)+'</h2>'+paragraph(c["question_en"])+paragraph(c["question_ru"])
            body+='<p>Сначала сформулируйте ответ самостоятельно, затем сравните с источником.</p><details><summary>Recall answer / Раскрыть ответ</summary>'
            for field,label in FIELDS:
                if c.get(field):body+='<h3>'+escape(label)+'</h3>'+paragraph(c[field])
            for label,value in c.get("additional_source",{}).items():
                if value:body+='<h3>'+escape(label)+'</h3>'+paragraph(value)
            return body+'</details><p>'+link(self.source(self.batches[name]["source"]["path"]),"Pinned source / Источник")+'</p>'
        if kind=="map":return body+self.canvas.render(key)
        if kind=="lab":
            lab=self.labs[key]
            body+='<h2>'+escape(key)+'</h2><p>Offline source files. Not runtime-qualified. Do not execute directly in the web service.</p>'
            for f in lab["files"]:
                p=ROOT/"labs"/key/f["path"]
                body+='<details><summary>'+escape(f["path"])+'</summary>'+paragraph(p.read_text(encoding="utf-8"))+'</details>'
            return body
        if kind=="assets":
            group=self.assets["groups"][key]
            if key=="labs":
                body+='<h2>Offline laboratory materials / Локальные материалы</h2>'
                for name in self.labs:body+='<p>'+link(PREFIX+"/lab/"+name,name)+'</p>'
            if key=="maps":
                body+='<p>Offline maps: '+str(len(self.canvas.maps))+'/'+str(len(group))+'</p>'
                for mid,m in self.canvas.maps.items():body+='<p>'+link(PREFIX+"/map/"+mid,Path(m["source"]["path"]).stem)+'</p>'
            body+='<p>External pinned source links; internet required. External documents are not embedded and labs are not executed here. Offline maps are available above.</p>'
            for a in group:
                if key=="labs" and not a["path"].endswith("/README.md"):continue
                body+='<p>'+link(self.source(a["path"]),a["path"])+'</p>'
            return body
        raise KeyError(path)
