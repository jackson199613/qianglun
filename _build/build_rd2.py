# -*- coding: utf-8 -*-
"""专利与标准 / 产学研合作 / 科研成果"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from layout import head, header, crumb, page_hero, footer
from common import w, ENDCTA, rnav, OUT

PAT = [
 ("ZL 2009 1 0111395.1","发明","2011.10.12"),("ZL 2014 1 0291237.X","发明","2018.05.08"),("ZL 2021 1 0134271.6","发明","2022.04.22"),
 ("ZL 2022 1 0134012.8","发明","2024.02.14"),("ZL 2021 1 0471041.9","发明","2021.04.29"),("ZL 2019 1 1403945.7","发明","2024.12.31"),
 ("ZL 2023 1 1040974.8","发明","2025.07.08"),("ZL 2023 1 0231250.5","发明","2023.03.10"),("ZL 2020 1 1109584.8","发明","2024.11.26"),
 ("ZL 2024 1 1283074.0","发明","2017.12.21"),("ZL 2024 1 0572502.5","发明","2024.05.10"),
 ("ZL 2017 2 1378834.1","实用新型","2018.06.05"),("ZL 2017 2 1376665.8","实用新型","2018.06.05"),("ZL 2017 2 1376664.3","实用新型","2018.06.05"),
 ("ZL 2017 2 1795746.1","实用新型","2018.08.03"),("ZL 2019 2 1734438.7","实用新型","2020.04.10"),("ZL 2019 2 1734461.6","实用新型","2020.06.16"),
 ("ZL 2019 2 1735144.6","实用新型","2020.07.14"),("ZL 2019 2 1735141.2","实用新型","2020.10.30"),("ZL 2019 2 2465370.3","实用新型","2020.12.22"),
 ("ZL 2020 2 0558722.X","实用新型","2021.01.15"),("ZL 2020 2 1220644.9","实用新型","2021.03.09"),("ZL 2020 2 0414913.9","实用新型","2021.03.30"),
 ("ZL 2021 2 0127010.7","实用新型","2021.09.28"),("ZL 2019 2 2322243.8","实用新型","2021.09.29"),("ZL 2021 2 0129052.4","实用新型","2021.11.16"),
 ("ZL 2021 2 0251585.X","实用新型","2021.11.16"),("ZL 2021 2 0129033.1","实用新型","2021.11.16"),("ZL 2021 2 0127012.6","实用新型","2021.11.16"),
 ("ZL 2021 2 0129057.7","实用新型","2021.11.16"),("ZL 2021 2 0907748.5","实用新型","2021.11.23"),("ZL 2021 2 0129056.2","实用新型","2021.11.23"),
 ("ZL 2021 2 0907724.X","实用新型","2021.12.24"),("ZL 2021 2 0907760.6","实用新型","2021.12.24"),("ZL 2021 2 1541137.X","实用新型","2021.12.24"),
 ("ZL 2022 2 0966008.3","实用新型","2022.08.19"),("ZL 2022 2 0998632.1","实用新型","2022.08.26"),("ZL 2022 2 1132553.9","实用新型","2023.07.18"),
 ("ZL 2022 2 1132551.X","实用新型","2023.07.18"),("ZL 2023 2 2921250.6","实用新型","2024.06.18"),("ZL 2023 2 2945736.3","实用新型","2024.06.25"),
 ("ZL 2023 2 2988579.4","实用新型","2024.08.13"),("ZL 2023 2 2988668.9","实用新型","2024.10.22"),("ZL 2024 2 0106452.7","实用新型","2024.10.22"),
 ("ZL 2024 2 1264011.6","实用新型","2025.03.04"),("ZL 2024 2 0841081.7","实用新型","2025.05.23"),("ZL 2024 2 2147560.1","实用新型","2025.06.17"),
 ("ZL 2024 2 2069636.3","实用新型","2025.06.24"),("ZL 2024 2 2251124.9","实用新型","2025.06.27"),("ZL 2024 2 2100741.9","实用新型","2025.07.08"),
 ("ZL 2024 2 2247620.7","实用新型","2025.08.12"),("ZL 2024 2 2739854.3","实用新型","2025.09.12"),("ZL 2024 2 2431640.X","实用新型","2025.09.12"),
 ("ZL 2024 2 2812222.5","实用新型","2025.10.17"),("ZL 2024 2 3000129.0","实用新型","2025.10.21"),
 ("ZL 2021 3 0253695.5","外观设计","2021.08.27"),("ZL 2024 3 0028573.X","外观设计","2024.01.14"),
]
def yr(d): return d.split('.')[0]
years = sorted({yr(d) for _, _, d in PAT}, reverse=True)
pat_rows = "".join(f'<tr data-tag="{t} Y{yr(d)}"><td class="num">{n}</td><td>{t}</td><td class="num">{d}</td></tr>' for n, t, d in PAT)
cnt = {"发明": 11, "实用新型": 44, "外观设计": 2}
# 2026.11.24 甲方2.0第21条：资料里没有专利证书扫描件，撤掉手画的“证书”图形，改为按类别统计（证书原件扫描件到位后可换成实拍）
def _pc(n, kind, note):
    return f'<div class="patc"><b class="num">{n}</b><span>项{kind}</span><em>{note}</em></div>'
# 2026.12.02 甲方8.0 第14/18条：授权专利统一为 62 项；专利墙说明调整，不再按方向罗列；12.03 甲方9.01 第7条：不叫「专利墙」，改为通俗的「专利成果」
cert_tiles = ('<div class="patc all"><b class="num">62</b><span>项授权专利</span><em>国家知识产权局授权</em></div>'
              '<div class="patc"><b class="num">5</b><span>项参与制修订国家标准</span><em>见下方标准清单</em></div>'
              '<div class="patc"><b class="num">1</b><span>项参与制修订行业标准</span><em>见下方标准清单</em></div>'
              '<div class="patc"><b style="font-family:\'Noto Serif SC\',serif;font-size:44px;font-weight:900">示范</b><span>国家知识产权示范企业</span><em>国家知识产权局</em></div>')

w('patents.html', head(
    "专利与标准 | 授权专利 62 项 · 国标 5 项 — 强纶新材",
    "强纶累计获得授权专利 62 项，参与制修订国家标准 5 项、行业标准 1 项，是全国颗粒表征与分检及筛网标委会委员单位。",
    "强纶专利,专利成果,国家标准,GB/T 20100,金属纤维标准,知识产权示范企业",
    "patents.html")
 + header('rd.html')
 + crumb([("科研创新", "rd.html"), ("专利与标准", None)])
 + page_hero("05", "PATENTS", "专利与标准",
             "<em>62 项</em>专利，<em>6 项</em>标准",
             "作为国家知识产权示范企业与全国颗粒表征与分检及筛网标准化技术委员会委员单位，强纶不仅做产品，也参与定义行业的度量方式。",
             [("62","项","授权专利"),("5","项","参与国家标准"),("1","项","参与行业标准")], bg="img/h15-patents.webp")
 + f"""<section class="sec"><div class="wrap">{rnav(4)}
  <div class="sec-h"><h2>专利成果</h2><p>公司坚持自主创新，累计获得国家知识产权局授权专利 62 项，是国家知识产权示范企业。</p></div>
  <div class="patwall rv">{cert_tiles}</div>
  <p class="tnote">专利证书原件可在来访交流时查阅。</p>

  <div class="sec-h" style="margin:86px 0 24px"><h2>参与制修订的标准</h2></div>
  <div class="tbl-wrap"><table class="tbl">
    <thead><tr><th>标准编号</th><th>标准名称</th><th>类型</th><th>状态</th><th class="num">公开时间</th></tr></thead>
    <tbody>
      <tr><td class="num">GB/T 20100—2016</td><td>不锈钢纤维烧结滤毡</td><td>国家标准</td><td>现行有效</td><td class="num">2016-02-24</td></tr>
      <tr><td class="num">GB/T 17492—2019</td><td>工业用金属丝编织网 技术要求和检验</td><td>国家标准</td><td>现行有效</td><td class="num">2019-12-10</td></tr>
      <tr><td class="num">GB/T 21648—2023</td><td>金属丝编织密纹网</td><td>国家标准</td><td>现行有效</td><td class="num">2023-09-07</td></tr>
      <tr><td class="num">GB/T 45969—2025</td><td>颗粒表征 术语</td><td>国家标准</td><td>现行有效</td><td class="num">2025-08-01</td></tr>
      <tr><td class="num">GB/T 5330—2025</td><td>工业用金属丝编织方孔筛网</td><td>国家标准</td><td>现行有效</td><td class="num">2025-10-31</td></tr>
      <tr><td class="num">JB/T 13511—2018</td><td>分离机械用柔性非织造过滤介质过滤性能测试方法</td><td>行业标准</td><td>现行有效</td><td class="num">2018-04-30</td></tr>
    </tbody>
  </table></div>
  <p class="tnote">以上标准主要起草人均含公司董事长兼总工黄朝强。公司同时是第八届全国分离机械标准化技术委员单位、第六届全国颗粒表征与分检及筛网标准化技术委员会委员单位。</p>
</div></section>"""
 + ENDCTA + footer())

# ════════ 产学研合作
COOP = [  # 2026.12.01 甲方7.0：只列合作机构与合作形式，不公开具体课题（避免暴露研发方向）；知名院校在前，闽江学院在龙岩学院前
 ("协同创新平台","厦门大学"),
 ("联合研发","同济大学、闽西职业技术学院"),
 ("联合研发中心","广东粤港澳大湾区黄埔材料研究院"),
 ("颗粒与筛网联合实验","中机研标准技术研究院（北京）有限公司"),
 ("联合研发","安徽理工大学"),
 ("校企产学研合作框架协议 · 联合研发","厦门理工学院"),
 ("共建孵化器","集美大学产业技术研究院"),
 ("联合研发","闽江学院、内蒙古工业大学"),
 ("联合研发 · 共建研究生专业实践基地","龙岩学院"),
]
coop_rows = "".join(f'<div class="row-i"><span class="dt">产学研</span><div><h4>{o}</h4><p>合作形式：{t}</p></div></div>' for t, o in COOP)

# 2026.12.31 客户：取消「产学研合作」板块，新增「研发团队」；产学研内容并入研发团队第二部分。
# 总经理「全国先进基础工艺人才」荣誉：客户资料未到，先不放。
STD_IMG = [("std-gbt20100", "GB/T 20100—2016", "不锈钢纤维烧结滤毡"),
           ("std-gbt21648", "GB/T 21648—2023", "金属丝编织密纹网"),
           ("std-gbt17492", "GB/T 17492—2019", "工业用金属丝编织网 技术要求和检验"),
           ("std-jbt13511", "JB/T 13511—2018", "分离机械用柔性非织造过滤介质 过滤性能测试方法")]
std_figs = "".join(f'<figure class="rv"><div class="pp"><img src="img/{f}.webp" alt="{c} {n}" loading="lazy"></div><figcaption><b>{c}</b><span>{n}</span></figcaption></figure>' for f, c, n in STD_IMG)

w('team.html', head(
    "研发团队 | 专家+企业家创始人 · 福建省产业领军团队 — 强纶新材",
    "强纶研发团队由创始人、董事长兼技术总工黄朝强带领，入选福建省产业领军团队；黄朝强是 5 项国家标准和 1 项行业标准的制定牵头人。团队与多所高校及科研院所开展产学研合作。",
    "强纶研发团队,黄朝强,创始人,国家标准,福建省产业领军团队,产学研合作",
    "team.html")
 + header('rd.html')
 + crumb([("科研创新", "rd.html"), ("研发团队", None)])
 + page_hero("06", "R&D TEAM", "研发团队",
             "专家带队，<em>把研发做进产品</em>",
             "研发团队由创始人、董事长兼技术总工黄朝强带领，入选福建省产业领军团队。", bg="img/h14-coop.webp")
 + f"""<section class="sec"><div class="wrap">{rnav(5)}
  <div class="fdr">
    <div class="fdr-h rv"><span class="eb">FOUNDER · 创始人</span><h2 class="fdr-t">专家<i>+</i>企业家</h2><p class="fdr-s">创始人</p></div>
    <div class="fdr-b rv">
      <h3>黄朝强<small>创始人 · 董事长兼技术总工</small></h3>
      <p>黄朝强，福建强纶新材料股份有限公司创始人、董事长兼技术总工，中南大学（国家“双一流”建设高校）硕士研究生毕业，是国内较早一批进入金属纤维行业的技术专家型企业家，深耕该行业三十余年，获评福建省高层次人才（C 类），所带领的研发团队入选福建省产业领军团队。</p>
      <div class="fdr-2">
        <div><b>作为专家</b><p>他是《不锈钢纤维烧结滤毡》《金属丝编织密纹网》《工业用金属丝编织网 技术要求和检验》《颗粒表征 术语》《工业用金属丝编织方孔筛网》5 项国家标准和《分离机械用柔性非织造过滤介质 过滤性能测试方法》行业标准的制定牵头人，主持科技部技术创新基金项目 2 项；带领研发团队独创复合拉拔核心工艺，推动形成柔性金属纤维及其功能性纺织品新兴行业。</p></div>
        <div><b>作为企业家</b><p>他主导公司战略制定与实施，把强纶建成国家高新技术企业、国内规模领先的金属纤维及制品企业。</p></div>
      </div>
    </div>
  </div>
  <div class="stdwall">{std_figs}</div>
</div></section>

<section class="sec alt" id="team"><div class="wrap">
  <div class="sec-h"><h2>研发团队</h2><p>团队依托强纶新材料创新研究院开展工作，入选福建省产业领军团队。</p></div>
  <div class="g3" style="margin-bottom:34px">
    <article class="card rv"><h3>福建省产业领军团队</h3><p>由创始人、董事长兼技术总工黄朝强带领。</p></article>
    <article class="card rv d1"><h3>省级研发平台</h3><p>省级新型研发机构、省级企业技术中心、省级博士后创新实践基地。</p></article>
    <article class="card rv d2"><h3>多个专业研究室</h3><p>覆盖材料制备、成型工艺、过滤净化与应用开发。</p></article>
  </div>

  <div class="sec-h" id="coop" style="margin-top:70px"><h2>产学研合作</h2><p>公司与多所高校及科研院所保持长期合作：包括联合研发、共建平台、实践基地与孵化器。</p></div>
  <div class="g4" style="margin-bottom:34px">
    <div class="card rv"><span class="n">12</span><h3>合作项目</h3><p>联合研发、共建平台与标准化合作</p></div>
    <div class="card rv d1"><span class="n">13</span><h3>合作机构</h3><p>高校、科研院所与标准研究机构</p></div>
    <div class="card rv d2"><span class="n">1</span><h3>博士后基地</h3><p>省级博士后创新实践基地</p></div>
    <div class="card rv d3"><span class="n">1</span><h3>研究生基地</h3><p>研究生专业实践基地（龙岩学院）</p></div>
  </div>
  <div class="coopgal">
    <figure class="rv"><img src="img/coop-xmut.webp" alt="厦门理工学院实践教学基地授牌" loading="lazy"><figcaption>厦门理工学院 · 实践教学基地</figcaption></figure>
    <figure class="rv d1"><img src="img/coop-lyu.webp" alt="龙岩学院实习实训基地授牌" loading="lazy"><figcaption>龙岩学院 · 实习实训基地</figcaption></figure>
  </div>
</div></section>"""
 + ENDCTA + footer())

# 旧地址 coop.html 跳到研发团队
open(os.path.join(OUT, 'coop.html'), 'w', encoding='utf-8').write('<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>研发团队 | 强纶新材</title><meta name="robots" content="noindex"><link rel="canonical" href="https://www.qlfiber.com/team.html"><meta http-equiv="refresh" content="0;url=team.html#coop"></head><body><a href="team.html#coop">研发团队</a></body></html>')

# ════════ 科研成果
w('achievements.html', head(
    "科研成果 | 省市级科技计划项目 — 强纶新材",
    "强纶承担省级科技计划项目 4 项、市级 2 项，授权专利 62 项，研发成果已应用于过滤净化、功能纺织与航空航天等领域。",
    "强纶科研成果,科技计划项目,省级项目,STS项目,成果转化",
    "achievements.html")
 + header('rd.html')
 + crumb([("科研创新", "rd.html"), ("科研成果", None)])
 + page_hero("07", "ACHIEVEMENTS", "科研成果",
             "立项之后，<em>要能变成产品</em>",
             "公司承担的省市级科技计划项目大多与在产产品线直接相关——立项课题的目标，就是解决产线上已经遇到的问题。",
             [("4","项","省级科技计划项目"),("2","项","市级科技计划项目"),("62","项","授权专利"),("12","%+","研发投入占收入")], bg="img/h16-achieve.webp")
 + f"""<section class="sec"><div class="wrap">{rnav(6)}
  <div class="sec-h"><h2>科技计划项目</h2><p>项目均围绕公司在产的过滤净化与功能纺织产品线开展。</p></div>
  <div class="g3">
    <article class="card rv"><span class="n">4</span><h3>省级科技计划项目</h3><p>含福建省创新资金项目、STS 项目等，均已立项。</p></article>
    <article class="card rv d1"><span class="n">2</span><h3>市级科技计划项目</h3><p>含龙岩市重大项目、科技小巨人认定资助项目。</p></article>
    <article class="card rv d2"><span class="n">62</span><h3>授权专利</h3><p>覆盖金属纤维制备、烧结滤材、过滤元件与净化装备。</p></article>
  </div>
  <p class="tnote">推荐单位均为龙岩高新技术产业开发区。</p>

  <div class="sec-h" style="margin:82px 0 24px"><h2>代表性成果转化</h2></div>
  <div class="g3">
    <!-- 2026.12.03 甲方10.01 第4条：三点为客户总经理总结，按原意润色；避免「第一」「首个」等绝对化用语 -->
    <article class="card rv"><h3>金属纤维烧结毡国产化</h3><p>自主研制并生产金属纤维烧结毡，推动了该类产品的国产化。</p></article>
    <article class="card rv d1"><h3>石化金属滤芯进口替代</h3><p>石化行业用金属滤芯实现国产化，打破了该领域长期依赖进口的局面。</p></article>
    <article class="card rv d2"><h3>参与制定烧结毡标准</h3><p>参与制定《不锈钢纤维烧结滤毡》（GB/T 20100—2016）等金属纤维烧结毡相关国家标准与行业标准。</p></article>
  </div>
  <div class="note" style="margin-top:40px"><b>奖项</b>：2022 年福建省百万职工「五小」创新大赛一等奖、2019 年三等奖；龙岩市专利奖三等奖；第八届龙岩市科技创新创业大赛三等奖；入围第十一届、第十五届中国创新创业大赛全国赛。</div>
</div></section>"""
 + ENDCTA + footer())
print('专利标准 / 产学研 / 科研成果 完成')
