"""Safe offline rendering of pinned Obsidian Canvas documents."""
import json
import math
import textwrap
from html import escape
from pathlib import Path

def h(value):return escape(str(value),quote=True)
def number(value):
    if type(value) not in (int,float) or not math.isfinite(value) or abs(value)>100000:
        raise ValueError("Invalid canvas coordinate")
    return value

def label(node):
    return str(node.get("text") or node.get("label") or node.get("file") or node.get("url") or node["id"])

def validate(m):
    if m["schema"]!=1 or not m["nodes"]:raise ValueError("Canvas schema")
    nodes={}
    for n in m["nodes"]:
        if n["id"] in nodes or n["type"] not in ("text","file","group","link"):raise ValueError("Canvas node")
        for k in ("x","y","width","height"):number(n[k])
        if n["width"]<=0 or n["height"]<=0:raise ValueError("Canvas size")
        nodes[n["id"]]=n
    for e in m["edges"]:
        if e["fromNode"] not in nodes or e["toNode"] not in nodes:raise ValueError("Dangling edge")
    return nodes

def anchor(n,side):
    x,y,w,hh=(n[k] for k in ("x","y","width","height"))
    return {"left":(x,y+hh/2),"right":(x+w,y+hh/2),"top":(x+w/2,y),"bottom":(x+w/2,y+hh)}.get(side,(x+w/2,y+hh/2))

class CanvasLibrary:
    def __init__(self,root,assets):
        self.maps={}
        for i,a in enumerate(assets["groups"]["maps"],1):
            mid=f"map-{i:02}"
            p=root/"knowledge"/"maps"/(mid+".json")
            if not p.exists():continue
            m=json.loads(p.read_text(encoding="utf-8"))
            if m["source"]!=a or m["repository"]!=assets["repository"] or m["commit"]!=assets["commit"]:raise ValueError("Canvas provenance")
            validate(m);self.maps[mid]=m
    def render(self,mid):
        m=self.maps[mid];nodes=validate(m)
        index={k:i for i,k in enumerate(nodes)}
        x=min(n["x"] for n in nodes.values())-30;y=min(n["y"] for n in nodes.values())-30
        w=max(n["x"]+n["width"] for n in nodes.values())-x+30
        hh=max(n["y"]+n["height"] for n in nodes.values())-y+30
        body='<h2>'+h(Path(m["source"]["path"]).stem)+'</h2><p>Offline source diagram. Select a node to read its original content below. / Нажмите на узел схемы.</p>'
        body+='<div style="overflow:auto"><svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Spring concept map" viewBox="'+f'{x} {y} {w} {hh}'+'" style="width:100%;min-width:720px;height:auto;background:#f8fafc">'
        body+='<defs><marker id="canvas-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#64748b"/></marker></defs>'
        for n in nodes.values():
            if n["type"]=="group":
                body+=f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["width"]}" height="{n["height"]}" rx="12" fill="#e2e8f0" stroke="#94a3b8"/>'
        for e in m["edges"]:
            a,b=anchor(nodes[e["fromNode"]],e.get("fromSide")),anchor(nodes[e["toNode"]],e.get("toSide"))
            marker=' marker-end="url(#canvas-arrow)"' if e.get("toEnd","arrow")=="arrow" else ""
            body+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="#64748b" stroke-width="3"{marker}/>'
            if e.get("label"):body+=f'<text x="{(a[0]+b[0])/2}" y="{(a[1]+b[1])/2-6}" font-size="14" fill="#334155">{h(e["label"])}</text>'
        for k,n in nodes.items():
            if n["type"]=="group":
                body+=f'<text x="{n["x"]+10}" y="{n["y"]+20}" font-size="16" fill="#334155">{h(label(n)[:100])}</text>';continue
            i=index[k];nx,ny,nw,nh=(n[k] for k in ("x","y","width","height"))
            body+=f'<a href="#node-{i}"><title>{h(label(n))}</title><rect x="{nx}" y="{ny}" width="{nw}" height="{nh}" rx="10" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>'
            size=max(8,min(18,nh/3));lines=textwrap.wrap(" ".join(label(n).split()),width=max(5,int((nw-20)/(size*.6)))) or [k]
            for j,line in enumerate(lines[:max(1,int((nh-12)/(size*1.25)))]):
                body+=f'<text x="{nx+10}" y="{ny+size+6+j*size*1.25}" font-size="{size}" fill="#0f172a">{h(line)}</text>'
            body+='</a>'
        body+='</svg></div><h3>Node details / Содержание узлов</h3>'
        for k,n in nodes.items():
            body+=f'<section id="node-{index[k]}"><h4>{h(label(n).splitlines()[0][:120] if label(n).splitlines() else k)}</h4><pre style="white-space:pre-wrap">{h(label(n))}</pre>'
            for e in m["edges"]:
                if e["fromNode"]==k:body+=f'<p>→ <a href="#node-{index[e["toNode"]]}">{h(label(nodes[e["toNode"]]).splitlines()[0][:120])}</a></p>'
            body+='</section>'
        return body
