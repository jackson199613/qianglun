# -*- coding: utf-8 -*-
"""强纶官网 · 公共页头/页脚/头部模板"""

SITE = "https://qianglun.netlify.app"
TEL_RAW = "15359927344"
TEL = "153 5992 7344"
ADDR = "福建省龙岩市东肖镇经济技术开发区黄邦路 11 号"
ICP = "闽ICP备2022016209号-1"

# 栏目 → (标题, 链接)   合同附件一（一）栏目与页面清单
LOGO = "img/logo.png"
CO = "福建强纶新材料股份有限公司"
CO_EN = "FUJIAN QL METAL FIBER CO., LTD."

# 主导航：(名称, 链接, [(子栏目, 链接)])
NAV = [
    ("首页", "index.html", []),
    ("关于强纶", "about.html", [("企业简介", "about.html"), ("发展历程", "history.html"), ("制造能力", "manufacturing.html"),
                            ("质量体系", "quality.html"), ("资质荣誉", "honors.html")]),  # 2026.12.02 甲方8.0：去掉企业文化、投资者关系
    ("产品中心", "products.html", [("过滤分离装备", "p-equipment.html"), ("滤芯与精密机加工件", "p-element.html"), ("金属纤维烧结毡", "p-felt.html"),
                             ("金属纤维与纱线", "p-yarn.html"), ("耐高温金属纤维制品", "p-fabric.html")]),  # 8.0：弱化事业部
    ("应用领域", "applications.html", [("过滤分离", "a-filtration.html"), ("功能纺织与智能穿戴", "a-textile.html"), ("玻璃制造", "a-glass.html"),
                                ("燃烧器用多孔材料", "a-burner.html"), ("水电解制氢及液流电池集流体", "a-hydrogen.html"), ("电磁屏蔽与防静电", "a-emi.html"), ("其他应用", "a-other.html")]),  # 10.01 第2条
    ("科研创新", "rd.html", [("科研总览", "rd.html"), ("研发中心与实验室", "lab.html"), ("检测能力", "testing.html"),
                         ("专利与标准", "patents.html"), ("产学研合作", "coop.html"), ("科研成果", "achievements.html")]),
    ("技术支持", "selector.html", [("选型指南", "selector.html"), ("技术文章", "insights.html"), ("常见问题", "faq.html"), ("名词解释", "glossary.html")]),
    ("新闻动态", "news.html", []),
    ("联系我们", "contact.html", [("联系方式", "contact.html"), ("样品申请", "sample.html"), ("人才招聘", "jobs.html")]),
]

# 子页 → 所属主栏目（用于高亮）
SECTION = {}
for _n, _h, _subs in NAV:
    SECTION[_h] = _h
    for _sn, _sh in _subs:
        SECTION.setdefault(_sh, _h)
SECTION.update({"job-detail.html": "contact.html", "search.html": "", "sitemap.html": "", "privacy.html": ""})


def brand_html(href="index.html"):
    return f'''<a class="brand" href="{href}" aria-label="{CO} 首页">
      <span class="bm"><img src="{LOGO}" alt="强纶新材 logo" width="56" height="56"></span>
      <span class="bt"><strong>{CO}</strong><small>{CO_EN}</small></span>
    </a>'''


def menu_html(active=""):
    cur = SECTION.get(active, active)
    out = []
    for name, href, subs in NAV:
        on = " on" if href == cur else ""
        if subs:
            sub = "".join(f'<a href="{sh}">{sn}</a>' for sn, sh in subs)
            out.append(f'<div class="mi has{on}"><a class="mt" href="{href}">{name}</a><button class="mx" type="button" aria-label="展开{name}"></button><div class="dd">{sub}</div></div>')
        else:
            out.append(f'<div class="mi{on}"><a class="mt" href="{href}">{name}</a></div>')
    return "".join(out)


ICONS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="i-arrow" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="i-msg" viewBox="0 0 24 24"><path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.5 8.5 0 0 1-3.8-.9L3 20.5l1.4-4.2A8.4 8.4 0 0 1 12 3.1a8.4 8.4 0 0 1 9 8.4z"/></symbol>
<symbol id="i-wechat" viewBox="0 0 24 24"><path d="M18.5753 13.7114C19.0742 13.7114 19.4733 13.2873 19.4733 12.8134C19.4733 12.3145 19.0742 11.9155 18.5753 11.9155C18.0765 11.9155 17.6774 12.3145 17.6774 12.8134C17.6774 13.3123 18.0765 13.7114 18.5753 13.7114ZM14.1497 13.7114C14.6485 13.7114 15.0476 13.2873 15.0476 12.8134C15.0476 12.3145 14.6485 11.9155 14.1497 11.9155C13.6508 11.9155 13.2517 12.3145 13.2517 12.8134C13.2517 13.3123 13.6508 13.7114 14.1497 13.7114ZM20.717 18.7516C20.5942 18.8253 20.5205 18.9482 20.5451 19.1202C20.5451 19.1693 20.5451 19.2185 20.5696 19.2676C20.6679 19.6854 20.8643 20.349 20.8643 20.3736C20.8643 20.4473 20.8889 20.4964 20.8889 20.5456C20.8889 20.6685 20.7907 20.7668 20.6679 20.7668C20.6187 20.7668 20.5942 20.7422 20.5451 20.7176L19.0961 19.882C18.9978 19.8329 18.875 19.7837 18.7522 19.7837C18.6786 19.7837 18.6049 19.7837 18.5558 19.8083C17.8681 20.0049 17.1559 20.1032 16.3946 20.1032C12.7352 20.1032 9.78815 17.6456 9.78815 14.5983C9.78815 11.5509 12.7352 9.09329 16.3946 9.09329C20.0539 9.09329 23.001 11.5509 23.001 14.5983C23.001 16.2448 22.1168 17.7439 20.717 18.7516ZM16.6737 8.09757C16.581 8.09473 16.488 8.09329 16.3946 8.09329C12.2199 8.09329 8.78815 10.9536 8.78815 14.5983C8.78815 15.1519 8.86733 15.6874 9.01626 16.1975H8.92711C8.04096 16.1975 7.15481 16.0503 6.3425 15.8296C6.26866 15.805 6.19481 15.805 6.12097 15.805C5.97327 15.805 5.82558 15.8541 5.7025 15.9277L3.95482 16.9334C3.90559 16.958 3.85635 16.9825 3.80712 16.9825C3.65943 16.9825 3.53636 16.8599 3.53636 16.7127C3.53636 16.6391 3.56097 16.59 3.58559 16.5164C3.6102 16.4919 3.83174 15.6824 3.95482 15.1918C3.95482 15.1427 3.97943 15.0691 3.97943 15.0201C3.97943 14.8238 3.88097 14.6766 3.75789 14.5785C2.05944 13.3765 1.00098 11.5858 1.00098 9.59876C1.00098 5.94369 4.5702 3 8.95173 3C12.7157 3 15.8802 5.16856 16.6737 8.09757ZM11.5199 8.51604C12.0927 8.51604 12.5462 8.03871 12.5462 7.4898C12.5462 6.91701 12.0927 6.46356 11.5199 6.46356C10.9471 6.46356 10.4937 6.91701 10.4937 7.4898C10.4937 8.06258 10.9471 8.51604 11.5199 8.51604ZM6.26045 8.51604C6.83324 8.51604 7.28669 8.03871 7.28669 7.4898C7.28669 6.91701 6.83324 6.46356 6.26045 6.46356C5.68767 6.46356 5.23421 6.91701 5.23421 7.4898C5.23421 8.06258 5.68767 8.51604 6.26045 8.51604Z"/></symbol>
<symbol id="i-channels" viewBox="0 0 24 24"><path d="M19.1937 3.18117C20.3555 2.71123 21.3487 3.16205 21.8663 4.45774C23.2592 7.94366 19.9988 21.1333 17.4407 21.1333C16.6131 21.1333 15.7836 20.4447 14.8173 19.2068C14.3818 18.6489 13.9272 17.9838 13.4597 17.2333C13.0858 16.6328 12.7182 16.0015 12.3651 15.3626L12.0001 14.6901L11.9825 14.722C11.5257 15.5772 11.0385 16.4327 10.5399 17.2333C10.0725 17.9838 9.61783 18.6489 9.18231 19.2068C8.21598 20.4447 7.38653 21.1333 6.55888 21.1333C4.00086 21.1333 0.740407 7.94366 2.13327 4.45778C2.6509 3.16204 3.64414 2.71123 4.80589 3.18117C5.6482 3.5219 6.57782 4.3366 7.61665 5.55703C8.23486 6.28331 8.88155 7.14336 9.54718 8.11022C10.2842 9.18072 11.0062 10.3255 11.6841 11.4699L12.0002 12.0085L12.3156 11.4699C12.8578 10.5544 13.4284 9.63861 14.0123 8.76083L14.4524 8.11022C15.1181 7.14336 15.7648 6.28331 16.383 5.55703C17.4218 4.3366 18.3514 3.5219 19.1937 3.18117ZM4.32415 4.35258C3.83357 4.15413 3.58079 4.26886 3.31915 4.92382C2.86195 6.06804 3.05394 8.9514 3.73172 12.1871L3.89027 12.9114L4.06441 13.6438C4.91993 17.1047 6.15077 19.8682 6.55888 19.8682C6.83822 19.8682 7.44795 19.362 8.17369 18.4323C8.57863 17.9136 9.00904 17.284 9.45462 16.5685C9.8163 15.9877 10.1733 15.3745 10.5167 14.7531L10.9319 13.9859L11.2802 13.315L10.916 12.6774L10.5842 12.1107C9.91996 10.9892 9.21275 9.86797 8.49374 8.82358C7.85084 7.88975 7.22921 7.06302 6.64196 6.37311C5.72617 5.29724 4.92611 4.59608 4.32415 4.35258ZM20.6804 4.92377C20.4188 4.26886 20.1661 4.15413 19.6755 4.35258C19.0735 4.59608 18.2735 5.29724 17.3577 6.37311C16.7704 7.06302 16.1488 7.88975 15.5059 8.82358C14.9307 9.6591 14.363 10.5438 13.8189 11.4384L13.2452 12.3998L12.7184 13.315L12.8991 13.6647L13.1443 14.1298C13.5889 14.9621 14.0628 15.7941 14.545 16.5685C14.9906 17.284 15.421 17.9136 15.8259 18.4323C16.5517 19.362 17.1614 19.8682 17.4407 19.8682C17.8488 19.8682 19.0797 17.1047 19.9352 13.6438L20.1094 12.9114C20.9137 9.3881 21.1715 6.1528 20.6804 4.92377Z"/></symbol>
<symbol id="i-douyin" viewBox="0 0 24 24"><path d="M16 8.24537V15.5C16 19.0899 13.0899 22 9.5 22C5.91015 22 3 19.0899 3 15.5C3 11.9101 5.91015 9 9.5 9C10.0163 9 10.5185 9.06019 11 9.17393V12.3368C10.5454 12.1208 10.0368 12 9.5 12C7.567 12 6 13.567 6 15.5C6 17.433 7.567 19 9.5 19C11.433 19 13 17.433 13 15.5V2H16C16 4.76142 18.2386 7 21 7V10C19.1081 10 17.3696 9.34328 16 8.24537Z"/></symbol>
<symbol id="i-search" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M12 19V5M6 11l6-6 6 6"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24"><path d="m5 13 4 4L19 7"/></symbol>
<symbol id="i-doc" viewBox="0 0 24 24"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></symbol>
<symbol id="i-dl" viewBox="0 0 24 24"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M7 10l5 5 5-5M12 15V3"/></symbol>
</defs></svg>"""


def head(title, desc, keywords="", canonical="", extra_css="", schema="", og_img="img/plant-cnc-film.webp"):
    cn = f'<link rel="canonical" href="{SITE}/{canonical}">' if canonical else ""
    kw = f'<meta name="keywords" content="{keywords}">' if keywords else ""
    sc = f'<script type="application/ld+json">{schema}</script>' if schema else ""
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{kw}
{cn}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/{og_img}">
<meta property="og:site_name" content="福建强纶新材料股份有限公司">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700&family=Noto+Serif+SC:wght@500;700;900&family=Cormorant+Garamond:ital,wght@1,500;1,600&family=Barlow+Condensed:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="page.css">
<link rel="stylesheet" href="theme-v4.css">
<link rel="stylesheet" href="v5.css">
{extra_css}
{sc}
</head>
<body class="go">
{ICONS}"""


def header(active=""):
    return f"""<header id="hdr" class="solid">
  <div class="util">
    <div class="wrap">
      <span>新三板挂牌企业 · 证券代码 <b class="num">872336</b></span>
      <nav class="util-links"><a href="https://yarn.qlfiber.com/" target="_blank" rel="noopener">纱线事业部官网</a><a href="https://shop143818143.taobao.com/" target="_blank" rel="noopener">淘宝官方店</a><a href="https://shop68071416lu466.1688.com/" target="_blank" rel="noopener">1688 工厂店</a></nav><nav class="util-r"><a href="jobs.html">人才招聘</a><a href="tel:{TEL_RAW}">销售热线 {TEL}</a><a href="https://qlfiber-en.netlify.app/" target="_blank" rel="noopener" class="en">English</a></nav>
    </div>
  </div>
  <div class="wrap nav">
    {brand_html()}
    <nav class="menu" id="menu">{menu_html(active)}</nav>
    <div class="nav-r">
      <button class="icon-b" id="searchBtn" aria-label="站内搜索"><svg class="i"><use href="#i-search"/></svg></button>
      <a class="pill pill-gold" href="contact.html#inq">在线询价<svg class="i"><use href="#i-arrow"/></svg></a>
      <button class="burger" id="burger" aria-label="打开菜单" aria-expanded="false"><svg class="i"><use href="#i-menu"/></svg></button>
    </div>
  </div>
  <div class="search" id="search" hidden>
    <div class="wrap"><svg class="i"><use href="#i-search"/></svg><input id="q" type="search" placeholder="搜索产品、应用场景或技术问题" aria-label="站内搜索"><button class="icon-b" id="searchX" aria-label="关闭搜索"><svg class="i"><use href="#i-x"/></svg></button></div>
    <div class="wrap hot">热门：<a href="p-equipment.html">收油系统</a><a href="p-element.html">烧结滤芯</a><a href="p-felt.html">烧结毡</a><a href="p-yarn.html">金属纤维线</a><a href="p-fabric.html">耐高温套管</a></div>
  </div>
</header>"""


def crumb(trail):
    """trail: [(名称, 链接或None)]，最后一项为当前页"""
    parts, items = [], []
    for i, (name, href) in enumerate([("首页", "index.html")] + trail):
        last = i == len(trail)
        parts.append(f'<span aria-current="page">{name}</span>' if last and href is None
                     else f'<a href="{href}">{name}</a>')
        items.append('{"@type":"ListItem","position":%d,"name":"%s"%s}' % (
            i + 1, name, f',"item":"{SITE}/{href}"' if href else ""))
    schema = '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[%s]}' % ",".join(items)
    return f"""<nav class="crumb" aria-label="面包屑"><div class="wrap">{'<i>/</i>'.join(parts)}</div></nav>
<script type="application/ld+json">{schema}</script>"""


def page_hero(idx, en, zh, h1, lead, kpis=None, bg=""):
    k = ""
    if kpis:
        k = '<div class="ph-k">' + "".join(
            f'<div><b class="num">{v}<sup>{u}</sup></b><span>{t}</span></div>' for v, u, t in kpis
        ) + "</div>"
    style = f' style="--phbg:url(\'{bg}\')"' if bg else ""
    cls = "ph has-bg" if bg else "ph"
    return f"""<section class="{cls}"{style}><div class="wrap">
  <div class="idx"><b>{idx}</b>{en} · {zh}</div>
  <h1>{h1}</h1>
  {f'<p class="ph-lead">{lead}</p>' if lead else ""}
  {k}
</div></section>"""


def footer():
    cols = ""
    for name, href, subs in NAV[1:6]:
        cols += f'<div><h5><a href="{href}">{name}</a></h5><ul>' + "".join(f'<li><a href="{sh}">{sn}</a></li>' for sn, sh in subs) + "</ul></div>"
    return f"""<footer>
  <div class="wrap ft">
    <div class="fbrand">
      {brand_html()}
      <p class="fslogan">强纶新材 · 智造未来</p>
      <p>专注金属纤维及其制品、过滤成套装备的研发、生产、销售与技术服务。</p>
      <ul class="fct"><li>销售热线 <a class="num" href="tel:{TEL_RAW}">{TEL}</a></li><li>企业邮箱 <a href="mailto:hcq@jl-jiber.com">hcq@jl-jiber.com</a></li><li>{ADDR}</li></ul>
      <div class="fqr">
        <button type="button" class="sq" aria-label="公众号"><i><svg class="i brand"><use href="#i-wechat"/></svg></i>公众号<span class="pop"><img src="img/qr-mp.webp" alt="强纶新材公众号二维码" loading="lazy"><b>公众号</b><em>微信扫一扫关注</em></span></button>
        <button type="button" class="sq" aria-label="视频号"><i><svg class="i brand"><use href="#i-channels"/></svg></i>视频号<span class="pop"><img src="img/qr-channels.webp" alt="强纶新材视频号二维码" loading="lazy"><b>视频号</b><em>微信扫一扫打开</em></span></button>
        <a class="sq" href="https://www.douyin.com/user/MS4wLjABAAAA0PFr_Jq_GxWs3z0qsuOEAX0AYbqEWlcrNGrXj_38tgIQrK6fG3V1MWPy_QD-iqcW" target="_blank" rel="noopener" aria-label="抖音"><i><svg class="i brand"><use href="#i-douyin"/></svg></i>抖音<span class="pop"><img src="img/qr-douyin.webp" alt="强纶新材抖音二维码" loading="lazy"><b>抖音</b><em>点击前往主页，或扫码</em></span></a>
      </div></div>
    {cols}
  </div>
  <div class="wrap fb">
    <span>© 2026 {CO} 版权所有 · <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener">{ICP}</a></span>
    <span><a href="sitemap.html">网站地图</a> · <a href="privacy.html">隐私政策</a> · <a href="privacy.html#legal">法律声明</a></span>
  </div>
</footer>

<div class="float">
  <a href="tel:{TEL_RAW}" aria-label="电话咨询"><svg class="i"><use href="#i-phone"/></svg><span class="tipx">{TEL}</span></a>
  <a href="contact.html#inq" aria-label="在线询价"><svg class="i"><use href="#i-msg"/></svg><span class="tipx">在线询价</span></a>
  <button id="toTop" aria-label="返回顶部"><svg class="i"><use href="#i-up"/></svg></button>
</div>
<nav class="mbar" aria-label="快捷操作">
  <a href="tel:{TEL_RAW}"><svg class="i"><use href="#i-phone"/></svg>电话</a>
  <a href="contact.html#wx"><svg class="i brand"><use href="#i-wechat"/></svg>微信</a>
  <a href="contact.html#inq" class="hl"><svg class="i"><use href="#i-msg"/></svg>询价</a>
</nav>
<script src="site.js"></script>
</body>
</html>"""
