# -*- coding: utf-8 -*-
"""应用方案：总览 + 7 个行业页"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from layout import head, header, crumb, page_hero, footer, SITE, TEL, TEL_RAW
from common import w, ENDCTA
from build_divisions_data import INTRO, SPEC, pname
from divisions import DIVS
PBY = {(d["key"], p["id"]): (d, p) for d in DIVS for p in d["products"]}

IND = [
 # 2026.12.03 甲方10.01 第2条：行业改为 6 个 + 其他应用，顺序按甲方清单；航空航天、汽车两个行业页已取消
 dict(f="a-filtration.html", gal=[("img/fts-site-huayou-v2.webp","大流量槽体方案"),("img/fts-bamo-03.webp","槽体与管路"),("img/fts-tank-02.webp","罐式收油系统"),("img/fts-scene-03.webp","过滤与除油联合装置")], en="FILTRATION", zh="过滤分离", img="img/pc-mach-fluid.webp", hero="img/fts-scene-01.webp",
      claim="高温、高粘、强腐蚀，<em>常规滤材扛不住的地方</em>",
      pain="化纤熔体与黏胶应用场景下，传统滤纸滤布不耐高温高压、金属网易堵塞易碎；萃取料液中的微米级乳化油又会污染后端树脂与膜。",
      solh="我们不是简单提供设备，我们是过滤问题的解决者",  # 12.22 客户改
      sol="以金属纤维烧结毡/烧结网为滤材的核心组件、搭配其他分离方式，结合强纶新材多年的过滤工程经验，在固液分离，油份回收，气体除尘为客户提供系统的工程解决方案。",
      prods=[("金属纤维烧结毡","p-felt.html","绝对精度 10–60μm，纳污量大、升压慢、可清洗再生"),
             ("滤芯与精密机加工件","p-element.html","熔体滤芯、水滤芯、除尘滤芯、叶片滤片，整体烧结成型"),
             ("过滤分离装备","p-equipment.html","纯物理预除油，单套可达 600 m³/h，油份可回收复用")],
      kpis=[("316L","","主流滤材材质"),("20","+","收油系统合作客户")],
      cases="广东芳源、华友钴业、江西铜业、格林美、湖南邦普、中国恩菲、紫金铜业等"),
 dict(f="a-textile.html", gal=[("img/yarn-rfid.webp","RFID 耐水洗标签"),("img/yarn-heatpad.webp","金属纤维发热片"),("img/yarn-thread.webp","金属纤维缝纫线"),("img/prod-heatwire.webp","强纶·金属纤维线")], en="SMART TEXTILE", zh="功能纺织与智能穿戴", img="img/yarn-wearable.webp", hero="img/yarn-wearable.webp",
      claim="把金属<em>织进衣服里</em>",
      solh="可以水洗的纯金属线",  # 12.24 客户：应对方案标题换成一句亮点话
      pain="智能穿戴的发热与信号传输要求材料柔软、耐水洗、弯折寿命长，普通金属丝难以兼顾。",
      sol="金属纤维可纺可织，制成导电纱、信号线、发热织物与吸音材料，兼具透气性与抗静电功能；公司金属纱线在电热面料领域应用广泛：可水洗的纯金属线供应给发热服制造商，这些制造商的发热服已用于冬奥会。",
      prods=[("金属纤维与纱线","p-yarn.html","金属纤维线、信号线、RFID 水洗标用线"),
             ("耐高温金属纤维制品","p-fabric.html","发热织物、机织布")],
      kpis=[("2","μm","纤维直径低至"),("316L","","标准材质")],
      cases="智能发热马甲、围脖、鞋袜、抱枕、毯子、手套；RFID 水洗标"),
 dict(f="a-glass.html", gal=[("img/sleeve-03.webp","钢化炉生产线现场"),("img/sleeve-04.webp","辊道包覆套管现场"),("img/sleeve-07.webp","扁平套管卷"),("img/tg-knit2.webp","针织金属套管")], en="GLASS", zh="玻璃制造", img="img/yarn-glassbelt.webp", hero="img/yarn-glassbelt.webp",
      claim="钢化炉里的每一次接触，<em>都不能划伤玻璃</em>",
      solh="不惧高温，全程为玻璃的输送保驾护航",  # 12.24 客户：应对方案标题换成一句亮点话
      pain="钢化炉陶瓷辊道、钢化齿条、玻璃吸盘与成型模具长期处于高温，常规包覆材料易老化、掉屑，直接造成玻璃划伤与良品率下降。",
      sol="耐高温金属纤维弹性套管、编织套管、带 / 布、绳、毡与线，耐 350~1100℃ 高温，用作物理钢化炉陶瓷辊套、化学钢化炉齿条防护套、玻璃吸盘与夹具缓冲垫、汽车玻璃成型模具框架包覆与模布等。",
      prods=[("耐高温金属纤维制品","p-fabric.html","弹性套管、编织套管、针织套管、机织带与机织布"),
             ("金属纤维与纱线","p-yarn.html","织造原料，可按幅宽与厚度定制")],
      kpis=[("350~1100","℃","耐温范围"),("6","类","耐热缓冲材料")],
      cases="玻璃深加工、汽车玻璃成型、建筑幕墙玻璃产线"),
 # 2026.12.03 甲方10.01 第2条：行业4、5 新增；文字取自《纤维及滤芯分册(25版)》「金属燃气片」与《强纶公司产品谱系(1).pdf》（燃烧器用毡子 / 制氢设备气体扩散层用毡）
 dict(f="a-burner.html", en="BURNER POROUS MEDIA", zh="燃烧器用多孔材料", img="img/ind-burner-13.webp", hero="img/h13-burner.webp",
      claim="燃气燃烧器用的<em>金属纤维多孔材料</em>",
      solh="高空隙，阻力均，让整个燃烧面红亮、处处均匀",  # 12.24 客户：应对方案标题换成一句亮点话
      pain="金属纤维燃烧器通常带有烧结表面或编织表面，用于烘烤、干燥、加热以及尾气控制，可提供几乎任意长度和宽度的均匀辐射区域。",
      sol="强纶可提供铁铬铝、310S 等特种材质的金属纤维烧结毡，作为燃气燃烧器的多孔介质与表面燃烧材料，并可根据客户需求提供更多解决方案。",
      prods=[], kpis=[],
      cases="燃气燃烧器多孔介质、表面燃烧用金属纤维烧结体"),
 dict(f="a-hydrogen.html", en="HYDROGEN & FLOW BATTERY", zh="水电解制氢及液流电池集流体", img="img/ind-h2-13.webp", hero="",
      claim="水电解制氢与液流电池的<em>金属纤维集流体</em>",
      solh="不只提供纤维毡，更为制氢储能定制集流体",  # 12.24 客户：应对方案标题换成一句亮点话
      pain="金属纤维烧结毡内部孔隙连通均匀、孔隙率高，同时具备金属的导电性能，可作为多孔导电材料使用。",
      sol="强纶可提供镍、钛、铜等特种材质的金属纤维烧结毡，用于水电解制氢设备的气体扩散层，以及液流电池的集流体。",
      prods=[], kpis=[],
      cases="水电解制氢设备气体扩散层；液流电池集流体"),
 dict(f="a-emi.html", en="EMI SHIELDING", zh="电磁屏蔽与防静电", img="img/ind-emi-12.webp", hero="img/h14-emi.webp",
      claim="屏蔽能力<em>不会被洗掉</em>",
      solh="不只做导电纱线，更提供洗不掉的屏蔽力",  # 12.24 客户：应对方案标题换成一句亮点话
      pain="涂层型导电织物在反复洗涤后屏蔽效能衰减；生产线与库房的静电积聚存在起火风险。",
      sol="导电性来自纯金属纤维本体而非涂层，混纺纱可水洗机洗而屏蔽能力不降；金属纤维编织带可用于设备静电泄放与接地搭接。",
      prods=[("金属纤维与纱线","p-yarn.html","混纺纱、缝纫线，按不锈钢纤维含量配比调整导电性"),
             ("耐高温金属纤维制品","p-fabric.html","机织布、编织带，用于屏蔽窗帘与接地搭接")],
      kpis=[("99","%+","典型屏蔽率"),("2","μm","纤维直径低至"),("316L","","标准材质")],
      cases="防静电工作服、防辐射服装、屏蔽窗帘、通讯电缆屏蔽层"),
 dict(f="a-other.html", en="OTHERS", zh="其他应用", img="img/media-04.webp", hero="img/plant-06.webp",
      claim="还有很多应用场景，<em>金属纤维都能上</em>",
      pain="新能源、环保、燃气燃烧、医药食品等更多行业，对兼具导电、耐高温与多孔结构的材料有持续需求。",
      sol="金属纤维同时具备导电导热导磁、耐高温耐腐蚀与多孔高比表面积特性，可按不同行业需求加工成纤维、毡、纱线与织物等形态。",
      prods=[("金属纤维烧结毡","p-felt.html","金属纤维烧结毡"),
             ("金属纤维与纱线","p-yarn.html","金属纤维与纱线"),
             ("滤芯与精密机加工件","p-element.html","各类定制滤芯")],
      kpis=[("5","类","产品"),("62","项","授权专利")],
      cases="新能源、环保、燃气燃烧、医药食品、电子通讯等"),
]

# 2026.12.03 甲方10.01 第2条：每个行业呈现的产品按甲方清单
# 过滤分离：过滤分离装备、滤芯与精密机加工件两个系列的全部产品 + 金属纤维烧结毡（单个产品）
# 2026.12.07 甲方12.0：燃烧器 / 制氢 / 电磁屏蔽三个行业改用场景图（取自《公司简介(2026版).pptx》第9、12、10页的燃气灶、新能源、电磁屏蔽服配图）；各页首屏 AI 渲染图换成资料里的实拍图；玻璃制造去掉已删除的耐高温金属纤维带 / 布
REL = {'a-filtration.html': {'prods': [('purify', 'tank'), ('purify', 'trough'), ('purify', 'gas'), ('machining', 'hydraulic'), ('machining', 'dust'), ('machining', 'air'), ('machining', 'fluid'), ('machining', 'parts'), ('media', 'felt')], 'img': 'img/pc-mach-fluid.webp', 'hero': 'img/h15-filtration.webp'},
       'a-textile.html': {'prods': [('yarn', 'thread'), ('yarn', 'spun'), ('yarn', 'coat')], 'img': 'img/ind-wear.webp', 'hero': 'img/h14-textile.webp'},
       'a-glass.html': {'prods': [('thermo', 'rope'), ('thermo', 'elastic'), ('thermo', 'braid')], 'img': 'img/sleeve-06-v2.webp', 'hero': 'img/h14-glass.webp'},
       'a-burner.html': {'prods': [('media', 'alloy', '强纶·特种材质烧结毡（铁铬铝、310S）', '以铁铬铝、310S 等特种材质制成的金属纤维烧结毡，适配高温氧化环境，用作燃气燃烧器的多孔介质与表面燃烧材料。')], 'img': 'img/ind-burner-13.webp', 'hero': 'img/h13-burner.webp'},
       'a-hydrogen.html': {'prods': [('media', 'alloy', '强纶·特种材质烧结毡（镍、钛、铜毡）', '以镍、钛、铜等特种材质制成的金属纤维烧结毡，孔隙连通均匀、孔隙率高并具备金属导电性，用于制氢设备气体扩散层与液流电池集流体。', 'img/pc-media-alloy-h2.webp')], 'img': 'img/ind-h2-13.webp', 'hero': ''},
       'a-emi.html': {'prods': [('yarn', 'fiber'), ('yarn', 'tape')], 'img': 'img/ind-emi-12.webp', 'hero': 'img/h14-emi.webp'},
       'a-other.html': {'prods': [('media', 'felt'), ('media', 'alloy'), ('yarn', 'fiber'), ('yarn', 'thread'), ('yarn', 'cloth')], 'img': 'img/other-network.webp', 'hero': 'img/h14-other.webp'}}
for _i in IND:
    _i.update(REL[_i['f']])

# 2026.12.04 甲方11.0 第3条：点「应用领域」直接出所有产品，上方按行业做小分类——效果参照「产品中心」
def indbar(cur):
    items = [("全部", "applications.html")] + [(i["zh"], i["f"]) for i in IND]
    return '<nav class="pillbar pcbar" aria-label="应用领域分类">' + "".join(
        f'<a class="pb {"on" if u == cur else ""}" href="{u}">{t}</a>' for t, u in items) + "</nav>"


# 2026.12.24 客户：应用领域的产品描述参照产品中心的排版（小标题 + 短段）
SPEC_OV = {
    '强纶·特种材质烧结毡（铁铬铝、310S）': [("铁铬铝、310S 等特种材质", "以铁铬铝、310S 等特种材质制成的金属纤维烧结毡。"),
                              ("适配高温氧化环境", "适配高温氧化环境，用作燃气燃烧器的多孔介质与表面燃烧材料。")],
    '强纶·特种材质烧结毡（镍、钛、铜毡）': [("镍、钛、铜等特种材质", "以镍、钛、铜等特种材质制成的金属纤维烧结毡。"),
                            ("孔隙均匀，具备导电性", "孔隙连通均匀、孔隙率高并具备金属导电性。"),
                            ("用于扩散层与集流体", "用于制氢设备气体扩散层与液流电池集流体。")],
}


def card_desc(k, d, p):
    sp = SPEC_OV.get(k[2]) if len(k) > 2 else SPEC.get((d['key'], p['id']))
    if not sp:
        return f"<p>{k[3] if len(k) > 3 else INTRO[(d['key'], p['id'])]}</p>"
    return '<div class="sp">' + "".join(f'<div class="si"><b>{t}</b><p>{x}</p></div>' for t, x in sp) + '</div>'


def ind_cards(i):
    out = ""
    for k in i["prods"]:
        d, p = PBY[k[:2]]
        label = k[2] if len(k) > 2 else p['name']
        out += f'''<article class="pc8 rv">
  <div class="im"><img loading="lazy" src="{k[4] if len(k) > 4 else p['img']}" alt="{label}"></div>
  <div class="bd"><h3 class="pn">{pname(label)}</h3>{card_desc(k, d, p)}</div>
</article>'''
    return out


ov_secs = "".join(f'''<div class="pcsec" id="ind-{i['f'][2:-5]}"><div class="pch rv"><h2>{i['zh']}</h2><p>{i['pain']}</p></div>
<div class="pcgrid">{ind_cards(i)}</div></div>''' for i in IND)

w('applications.html', head(
    "应用领域 | 过滤分离 · 功能纺织 · 玻璃制造 · 燃烧器 · 制氢与液流电池 · 电磁屏蔽",
    "强纶金属纤维材料的应用领域与对应产品：过滤分离、功能纺织与智能穿戴、玻璃制造、燃烧器用多孔材料、水电解制氢及液流电池集流体、电磁屏蔽与防静电、其他应用。",
    "金属纤维应用,过滤分离方案,智能穿戴,玻璃制造,燃烧器多孔材料,水电解制氢,液流电池集流体,电磁屏蔽,防静电",
    "applications.html", og_img="img/pc-mach-fluid.webp")
 + header('applications.html')
 + crumb([("应用领域", None)])
 + page_hero("01", "APPLICATIONS", "应用领域",
             "在严苛的应用场景里，<em>经受检验</em>",
             "六个行业，各有需求。下面按行业列出强纶的相关产品；点击上方分类，可查看该行业的应用方案。",
             [("6","个","覆盖行业"),("5","类","产品"),("2002","","服务起始")])
 + f"""<main>
<section class="sec pc8wrap"><div class="wrap">
  {indbar('applications.html')}
  {ov_secs}
</div></section>
</main>"""
 + ENDCTA + footer())

# 白底产品图整张显示（不裁切）；现场照片铺满 4:3 画框
SOL_CONTAIN = {"img/media-09.webp", "img/yarn-wearable.webp"}

def rel_cards(i):
    out = ""
    for k in i["prods"]:
        d, p = PBY[k[:2]]
        label = k[2] if len(k) > 2 else p['name']
        fit = " contain" if p.get("fit") == "contain" else ""
        # 2026.12.04 甲方11.0 第1条：行业页的相关产品，简介完整展示，去掉「查看产品」，卡片不再跳转
        out += f'''<article class="rpc rpc-full rv"><div class="im{fit}"><img loading="lazy" src="{k[4] if len(k) > 4 else p['img']}" alt="{label}"></div>
<div class="bd"><span class="cat">{d['cat']}</span><h3 class="pn">{pname(label)}</h3>{card_desc(k, d, p)}</div></article>'''
    return out


for n, i in enumerate(IND):
    if i['f'] == 'a-other.html':
        continue
    kpi = [(a, b, c) for a, b, c in i['kpis']]
    names = "、".join((k[2] if len(k) > 2 else PBY[k[:2]][1]["name"]) for k in i["prods"][:6])
    w(i['f'], head(
        f"{i['zh']} | 应用方案 — 强纶新材",
        f"{i['zh']}行业的金属纤维应用方案：{i['pain'][:60]}……相关产品：{names}等。",
        f"{i['zh']},金属纤维{i['zh']},{i['zh']}解决方案,强纶新材",
        i['f'], og_img=i['img'])
     + header('applications.html')
     + crumb([("应用方案", "applications.html"), (i['zh'], None)])
     + page_hero(f"{n+1:02d}", i['en'], i['zh'], i['claim'], i['pain'], kpi, bg=i['hero'])
     + f"""<section class="sec"><div class="wrap">
  {indbar(i['f'])}
  <div class="g2 wide sol2">
    <div class="prose rv">
      <h3 class="onel" style="margin-top:0">{i.get('solh', '强纶的应对方案')}</h3>
      <p>{i['sol']}</p>
      <h3>典型应用</h3>
      <p>{i['cases']}</p>
    </div>
    <figure class="solimg{' contain' if i['img'] in SOL_CONTAIN else ''} rv d1"><img src="{i['img']}" alt="{i['zh']}" loading="lazy"></figure>
  </div>

  <div class="sec-h" style="margin:72px 0 26px"><h2>相关产品</h2><p>以下产品均可用于{i['zh']}。</p></div>
  <div class="rpcs{' c4' if len(i['prods']) % 3 and len(i['prods']) % 4 == 0 else ''}">{rel_cards(i)}</div>

  <div class="buyrow" style="margin-top:48px">
    <a class="pill pill-ink" href="contact.html#inq">提交{i['zh']}询盘<svg class="i"><use href="#i-arrow"/></svg></a>
    <a class="pill pill-line" href="sample.html">申请样品</a>
    <a class="pill pill-line" href="contact.html">联系我们</a>
  </div>
</div></section>"""
     + ENDCTA + footer())

OTHER_PROPS = [
    ("导电 · 导热 · 导磁", "能传导电流、热量与信号，可做加热、屏蔽与防静电。"),
    ("耐高温 · 耐腐蚀", "在高温、酸碱等严苛环境中长期稳定，不易老化。"),
    ("多孔 · 高比表面积", "烧结成毡后孔隙连通均匀，可过滤、可分离、可承载。"),
    ("柔软 · 可纺可织", "像纤维一样缝纫、编织、针织，能织进布料、缝进衣物。"),
    ("可烧结 · 可成型", "做成毡、滤芯、滤片、套管与各类异形件。"),
    ("可复合 · 可定制", "材质、纤维直径与产品形态，可按需求组合开发。"),
]
OTHER_DIRS = [  # 2026.12.01 甲方7.0：只列行业名称，不写具体用途、不写未公开的新方向
    ("新能源", ""), ("石油化工", ""), ("有色冶金", ""), ("环保", ""),
    ("燃气燃烧", ""), ("医药食品", ""), ("电子通讯", ""), ("电线电缆", ""),
    ("半导体封装", ""), ("包装印刷", ""), ("燃气轮机", ""), ("船舶", ""),
]


def other_page(n, i):
    props = "".join(f'<div class="oprop rv"><span class="num">{k+1:02d}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d) in enumerate(OTHER_PROPS))
    done = "".join(f'<a href="{x["f"]}">{x["zh"]}</a>' for x in IND if x["f"] != "a-other.html")
    w(i['f'], head(
        "其他应用 | 金属纤维的无限可能 — 强纶新材",
        "金属纤维兼具导电导热、耐高温耐腐蚀、多孔与可纺可织等特性，理论上可以用在各行各业。您的行业不在我们已列出的领域？欢迎带着需求联系强纶，一起开发新的应用。",
        "金属纤维,耐高温,耐腐蚀,导电,多孔材料,金属纤维定制,强纶新材",
        i['f'], og_img=i['img'])
     + header('applications.html')
     + crumb([("应用方案", "applications.html"), (i['zh'], None)])
     + f"""<section class="ph has-bg othhero" style="--phbg:url('{i['hero']}')"><div class="wrap">
  <div class="idx"><b>{n+1:02d}</b>{i['en']} · {i['zh']}</div>
  <h1>金属纤维的应用，<br>远不止于此</h1>
  <p class="ph-lead">金属纤维兼具导电、耐高温、耐腐蚀与多孔等特性，理论上很多行业都有可能用得上；还有很多行业，我们暂时没有接触到，也暂时没有想到。</p>
  <div class="othdone"><span>已走过的路</span>{done}</div>
</div></section>

<section class="sec"><div class="wrap">
  {indbar(i['f'])}
  <div class="sh rv"><h2>为什么说金属纤维有无限可能</h2>
  <p>一根金属纤维，同时拥有金属与纤维两种属性。把下面这些特性组合起来，能用的地方远比我们列出的多。</p></div>
  <div class="oprops">{props}</div>
</div></section>

<!-- 2026.12.03 甲方10.01 第2条：其他应用保留，但不再罗列「更多应用领域」 -->

<section class="othcall" style="--bg:url('{i['img']}')"><div class="wrap">
  <div class="oc-t rv">
    <span class="eb">YOUR INDUSTRY · 您的行业</span>
    <h2>您的行业，也许就是下一个</h2>
    <p>每个人都有自己的盲区：您最懂您的行业，我们最懂金属纤维。如果您觉得自己的行业也能用上金属纤维——哪怕只是一个想法——欢迎带着需求来找我们。一次交流，就可能打开一个新的应用方向。</p>
    <div class="acts"><a class="pill pill-gold" href="contact.html#inq">提交您的应用需求<svg class="i"><use href="#i-arrow"/></svg></a><a class="pill pill-line lt" href="tel:{TEL_RAW}">电话 {TEL}</a></div>
  </div>
  <ol class="oc-steps rv">
    <li><b>01</b><h3>告诉我们您的场景</h3><p>您的行业、使用环境，以及想解决的问题。</p></li>
    <li><b>02</b><h3>一起评估可行性</h3><p>研发与工程团队从材料、形态与工艺上一起分析。</p></li>
    <li><b>03</b><h3>共同把想法做成产品</h3><p>从材料选型到产品形态，和您一起推进。</p></li>
  </ol>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-h" style="margin:0 0 26px"><h2>可以从这些材料开始</h2><p>金属纤维、烧结毡、纱线与织物——新应用往往从这几种基础形态出发。</p></div>
  <div class="rpcs">{rel_cards(i)}</div>
  <p class="othend rv">每一个新需求，都会让金属纤维走得更远；这也是强纶面向未来的无限可能。</p>
</div></section>"""
     + ENDCTA + footer())


for n, i in enumerate(IND):
    if i['f'] == 'a-other.html':
        other_page(n, i)

print(f'应用方案完成：总览 + {len(IND)} 个行业页')
