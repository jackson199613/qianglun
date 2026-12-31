# -*- coding: utf-8 -*-
"""产品中心：总览（五大事业部产品树）+ 5 个事业部页（2026.11.23 客户反馈改版）

每个事业部页按客户给的核心逻辑：
  我的产品是什么？ → 我的特点是哪些？ → 我的应用场景是什么？
不放规格参数表与细数据；不放交付 / 发运实拍。
"""
import json
from common import w, ENDCTA
from layout import head, header, footer, crumb, page_hero, SITE
from divisions import DIVS
from contacts import BY_KEY, dept_block

ARW = '<svg class="i"><use href="#i-arrow"/></svg>'


# 2026.12.01 甲方7.0：关键词以性能特点为主（潜在用户会搜的词）
KW = {
    "purify": ["固液分离", "气固分离", "油水分离", "油份回收", "高温烟气除尘", "收油系统"],
    "machining": ["金属滤芯", "耐高温", "耐腐蚀", "可清洗再生", "过滤精度", "非标定制"],
    "media": ["金属纤维烧结毡", "耐高温", "耐腐蚀", "高孔隙率", "纳污量大", "可清洗再生", "过滤精度"],
    "yarn": ["不锈钢纤维", "导电纱", "导电", "防静电", "电磁屏蔽", "耐高温", "耐水洗", "柔软耐弯折"],
    "thermo": ["耐高温", "耐腐蚀", "耐磨损", "抗静电", "柔软不掉毛", "耐高温套管", "玻璃钢化"],
}

# 2026.12.02 甲方8.0 第10/11/22条：弱化事业部；产品中心只展示产品——图片 + 产品名 + 一段简介
# 简介严格取自「二.产品资料」各文件夹里的产品描述，不写具体数字（防竞品套信息）
from build_divisions_data import INTRO, CAT_DESC, SPEC, pname


# 2026.12.07 甲方12.0 第7条：首屏 AI 渲染图换成资料里的实拍图（滤芯 / 烧结毡取自《5.产品应用场景图/滤材》，热动取自《热动事业部/产品图片/针织金属套2.JPG》）
HERO = {"purify": "img/h14-equipment.webp", "machining": "img/h12-element.webp", "media": "img/h12-felt.webp",
        "yarn": "img/h16-yarn-all3.webp", "thermo": "img/h16-thermo2.webp"}


def catbar(cur):
    items = [("全部", "products.html")] + [(d["cat"], d["file"]) for d in DIVS]
    return '<nav class="pillbar pcbar" aria-label="产品分类">' + "".join(
        f'<a class="pb {"on" if u == cur else ""}" href="{u}">{t}</a>' for t, u in items) + "</nav>"


def spec_html(k, i):
    # 2026.12.22 客户：产品说明要有小标题、分段，拒绝大篇幅
    sp = SPEC.get((k, i))
    if not sp:
        return f"<p>{INTRO[(k, i)]}</p>"
    return '<div class="sp">' + "".join(f'<div class="si"><b>{t}</b><p>{x}</p></div>' for t, x in sp) + '</div>'


def pcards(ds):
    out = ""
    for d in ds:
        for p in d["products"]:
            out += f'''<article class="pc8 rv" id="{p['id']}">
  <div class="im"><img loading="lazy" src="{p['img']}" alt="{p['name']}"></div>
  <div class="bd"><h3 class="pn">{pname(p['name'])}</h3>{spec_html(d['key'], p['id'])}</div>
</article>'''
        # 2026.12.31 客户：滤芯分类 5 个产品，第 6 格空着，放一块「新材料，无限可能」
        if d["key"] == "machining":
            out += '''<aside class="pc8 pcslo rv" aria-label="新材料，无限可能"><div class="slo"><i class="en">NEW MATERIALS</i><b>新材料</b><span class="ln"></span><b class="g">无限可能</b><i class="en2">QL METAL FIBER</i></div></aside>'''
    return out


def grid_page(fname, ds, title, desc, kw, h1, lead, bg):
    sections = ""
    if len(ds) > 1:
        for d in ds:
            sections += f'''<div class="pcsec" id="cat-{d['key']}"><div class="pch rv"><h2>{d['cat']}</h2><p>{CAT_DESC[d['key']]}</p></div>
<div class="pcgrid">{pcards([d])}</div></div>'''
    else:
        sections = f'''<div class="pcgrid">{pcards(ds)}</div>'''
    html = head(title, desc, kw, fname, og_img=ds[0]["cover"]) + header(fname) + crumb(
        [("产品中心", "products.html")] + ([(ds[0]["cat"], None)] if len(ds) == 1 else [])) + page_hero(
        "PRODUCTS", "PRODUCT CENTER", "产品中心", h1, lead, bg=bg) + f'''
<main>
<section class="sec pc8wrap"><div class="wrap">
  {catbar(fname)}
  {sections}
</div></section>
</main>
''' + ENDCTA + footer()
    w(fname, html)


def products_page():
    grid_page("products.html", DIVS,
        "产品中心 | 过滤分离装备 · 滤芯 · 金属纤维烧结毡 · 金属纤维与纱线 · 耐高温金属纤维制品 — 强纶新材",
        "强纶新材产品中心：过滤分离装备、滤芯与精密机加工件、金属纤维烧结毡、金属纤维与纱线、耐高温金属纤维制品。",
        ",".join(p["name"] for d in DIVS for p in d["products"]) + ",强纶新材",
        "从一根金属纤维，<em>到成套过滤装备</em>",
        "强纶以自产金属纤维为源头，延伸出过滤分离装备、滤芯与精密机加工件、金属纤维烧结毡、金属纤维与纱线、耐高温金属纤维制品五类产品。",
        "img/h16-products2.webp")  # 2026.12.07 甲方12.0 第7条：原图不是真实纤维，换成车间金属纤维实拍


def division_page(d):
    grid_page(d["file"], [d],
        f"{d['cat']} | " + "、".join(p["name"] for p in d["products"]) + " — 强纶新材产品中心",
        f"强纶新材{d['cat']}：" + "、".join(p["name"] for p in d["products"]) + "。",
        ",".join([p["name"] for p in d["products"]] + KW.get(d["key"], []) + ["强纶新材"]),
        d["cat"], CAT_DESC[d["key"]], HERO[d["key"]])


products_page()
for d in DIVS:
    division_page(d)
