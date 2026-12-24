# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from layout import head, header, crumb, page_hero, footer
from common import w, anav, ENDCTA

# ───────────────────────────── 4. 质量体系
w('quality.html', head(
    "质量体系 | 强纶新材",
    "通过 GB/T 19001-2016 / ISO 9001:2015 质量管理体系认证（证书号 00224Q21982R1M），覆盖金属纤维及金属线、耐高温金属膜滤料、多层金属烧结网、金属过滤元件的设计、生产和售后服务。",
    "强纶质量体系,ISO9001,质量管理体系认证,检验流程,质量控制",
    "quality.html", og_img="img/cert-iso9001.webp")
 + header('about.html')
 + crumb([("关于强纶", "about.html"), ("质量体系", None)])
 + page_hero("04", "QUALITY", "质量体系",
             "过滤产品的质量，<em>落实在客户的产线上</em>",
             "公司已建立覆盖来料检验、过程控制、出厂检验的完整质量控制流程，并通过 ISO 9001 质量管理体系认证与国军标质量管理体系认证；同时建立环境、职业健康安全管理体系，形成三体系运行。")
 + f"""<section class="sec"><div class="wrap">{anav(3)}
  <div class="g2 wide qcols">
    <div class="prose rv">
      <h3 style="margin-top:0">四道检验关口</h3>
      <p><strong>来料检验 IQC</strong>：原材料入厂按牌号、丝径、化学成分与力学性能抽检，合金材质留样备查。</p>
      <p><strong>过程控制 IPQC/PQC</strong>：拉拔、成条、铺网、烧结、折波、焊接等关键工序设置控制点，按《产品监视与测量控制程序》（QL-CP-25-D1）执行，工序记录可追溯。</p>
      <p><strong>成品检验 FQC</strong>：按型号逐项检测过滤精度、气泡点压力、透气值、厚度与外观；过滤元件另做压力与密封试验。</p>
      <p><strong>出货检验 OQC</strong>：发货前最后的把关，核对订单、数量、包装、标签、型号、批次、随货资料和运输防护。</p>
    </div>
    <div class="rv d1">
      <h3 style="font-family:'Noto Serif SC',serif;font-size:21px;font-weight:700;margin-bottom:20px">管理体系认证</h3>
      <div class="certs certs4" style="grid-template-columns:1fr 1fr">
        <figure><img src="img/cert-iso9001.webp" alt="质量管理体系认证证书" loading="lazy"><figcaption class="cc"><b>ISO 9001</b><span>质量管理体系</span><small>证书号 00224Q21982R1M</small><small>有效期至 2027.04.11</small></figcaption></figure>
        <figure><img src="img/cert-iso14001-cn.webp" alt="环境管理体系认证证书" loading="lazy"><figcaption class="cc"><b>ISO 14001</b><span>环境管理体系</span><small>证书号 00224E31380R1M</small><small>有效期至 2027.04.11</small></figcaption></figure>
        <figure><img src="img/cert-iso45001-cn.webp" alt="职业健康安全管理体系认证证书" loading="lazy"><figcaption class="cc"><b>ISO 45001</b><span>职业健康安全管理体系</span><small>证书号 00224S21241R1M</small><small>有效期至 2027.04.11</small></figcaption></figure>
        <figure><img src="img/cert-gjb9001c.webp?v=2" alt="武器装备质量管理体系认证证书（国军标 GJB 9001C）" loading="lazy"><figcaption class="cc"><b>GJB 9001C</b><span>国军标质量管理体系</span><small>注册号 24QJ30779R2M</small><small>有效期至 2027.10.09</small></figcaption></figure>
      </div>
    </div>
  </div>

  <div class="sec-h" style="margin:92px 0 32px"><h2>参与制修订的<em>国家与行业标准</em></h2><p>公司是全国颗粒表征与分检及筛网标准化技术委员会委员单位，主要起草人均含公司董事长兼总工黄朝强。</p></div>
  <div class="tbl-wrap"><table class="tbl">
    <thead><tr><th>标准编号</th><th>标准名称</th><th>类型</th><th>状态</th><th>公开时间</th></tr></thead>
    <tbody>
      <tr><td class="num">GB/T 20100—2016</td><td>不锈钢纤维烧结滤毡</td><td>国家标准</td><td>现行有效</td><td class="num">2016-02-24</td></tr>
      <tr><td class="num">GB/T 17492—2019</td><td>工业用金属丝编织网 技术要求和检验</td><td>国家标准</td><td>现行有效</td><td class="num">2019-12-10</td></tr>
      <tr><td class="num">GB/T 21648—2023</td><td>金属丝编织密纹网</td><td>国家标准</td><td>现行有效</td><td class="num">2023-09-07</td></tr>
      <tr><td class="num">GB/T 45969—2025</td><td>颗粒表征 术语</td><td>国家标准</td><td>现行有效</td><td class="num">2025-08-01</td></tr>
      <tr><td class="num">GB/T 5330—2025</td><td>工业用金属丝编织方孔筛网</td><td>国家标准</td><td>现行有效</td><td class="num">2025-10-31</td></tr>
      <tr><td class="num">JB/T 13511—2018</td><td>分离机械用柔性非织造过滤介质过滤性能测试方法</td><td>行业标准</td><td>现行有效</td><td class="num">2018-04-30</td></tr>
    </tbody>
  </table></div>
  <p class="tnote">合计参与制修订国家标准 5 项、行业标准 1 项。完整专利与标准清单见<a href="patents.html" style="border-bottom:2px solid var(--gold)">专利与标准</a>。</p>
</div></section>"""
 + ENDCTA + footer())

# ───────────────────────────── 5. 资质荣誉
HON = {
 "国家级": ["国家级专精特新“小巨人”企业","国家高新技术企业","国家知识产权示范企业",
            "全国过滤与分离产业技术创新常务理事单位（2016—2020）","第八届全国分离机械标准化技术委员单位（2021—2026.8）",
            "第五届全国颗粒表征与分检及筛网标准化技术委员会先进集体单位","第六届全国颗粒表征与分检及筛网标准化技术委员会委员单位（2019—2024）",
            "入围第十一届中国创新创业大赛全国赛"],
 "省级": ["福建省科技型企业证书（2018—2022）","福建省科技小巨人领军企业证书（2018—2020）","福建省第五批省级新型研发机构",
          "福建省知识产权优势企业","省高新技术企业证书（2024—2027）","2022 年省级企业技术中心","省级博士后创新实践基地",
          "2023 年省专精特新中小企业（首批）","2022 年福建省百万职工“五小”创新大赛一等奖","2019 年福建省百万职工“五小”创新大赛三等奖",
          "2022 年第十一届中国创新创业大赛（福建赛区）暨第十届福建创新创业大赛优胜奖","首批省“创业之星”人才"],
 "市级": ["龙岩市军民融合企业","龙岩市科技小巨人领军企业","2019 年市级工业设计中心","市级企业技术中心","龙岩市专利奖三等奖",
          "第八届龙岩市科技创新创业大赛三等奖","龙岩市军民融合发展第二届监事会监事长单位","龙岩市军民两用重点企业",
          "龙岩市军民两用协同创新中心","市科技创新人才飞地","2016—2017 年度龙岩市守合同重信企业","2018—2019 年度龙岩市守合同重信企业",
          "2025 年度龙岩市首批“产业银发人才”","2025 年龙岩市企业创新英才"],
 "区级": ["2017 年度区潜力成长企业","2018 年度“重点税源企业”称号","先进基层党组织"],
}
hon_html = ""
for lv, items in HON.items():
    lis = "".join(f'<div class="row-i" data-tag="{lv}"><span class="dt">{lv}</span><h4>{t}</h4><span class="tg">{lv}</span></div>' for t in items)
    hon_html += f'<div class="rv"><h3 style="font-family:\'Noto Serif SC\',serif;font-size:22px;font-weight:700;margin:52px 0 6px">{lv} <span class="hcnt">{len(items)} 项</span></h3><div class="rows">{lis}</div></div>'

HON_GAL = [
 ("国家级", [("hon-01", "全国过滤与分离产业技术创新常务理事单位"), ("hon-02", "全国分离机械标准化技术委员会委员单位"),
            ("hon-04", "全国颗粒表征与分检及筛网标准化技术委员会委员单位"), ("hon-05", "入围第十一届中国创新创业大赛全国赛")]),
 ("省级", [("hon-09", "福建省省级新型研发机构"), ("hon-10", "福建省知识产权优势企业"), ("hon-13", "省级企业技术中心"),
          ("hon-14", "省级博士后创新实践基地"), ("hon-16", "福建省专精特新中小企业"), ("hon-17", "高新技术企业"),
          ("hon-06", "福建省科技型企业"), ("hon-12", "福建省百万职工“五小”创新大赛一等奖")]),
 ("市级", [("hon-19", "龙岩市科技小巨人领军企业"), ("hon-21", "市级工业设计中心"), ("hon-22", "市级企业技术中心"),
          ("hon-24", "龙岩市专利奖三等奖")]),
]
# 2026.12.22 客户：证书“太多了，混在一起不分，选几张含金量高的” → 不再分国家级/省级/市级三组，合并为一组 8 张
HON_PICK = [("hon-17", "高新技术企业"), ("hon-02", "全国分离机械标准化技术委员会委员单位"),
            ("hon-04", "全国颗粒表征与分检及筛网标准化技术委员会委员单位"), ("hon-09", "福建省省级新型研发机构"),
            ("hon-13", "省级企业技术中心"), ("hon-14", "省级博士后创新实践基地"),
            ("hon-10", "福建省知识产权优势企业"), ("hon-16", "福建省专精特新中小企业")]
hon_gal = '<div class="hongrp rv"><div class="hongal">' + "".join(
    f'<figure><div class="fr"><img loading="lazy" src="img/{f}.webp" alt="{t}"></div><figcaption>{t}</figcaption></figure>' for f, t in HON_PICK) + '</div></div>'

w('honors.html', head(
    "资质荣誉 | 强纶新材",
    "强纶新材资质荣誉：国家级 5 项、省级 9 项、市级 10 项，含省级新型研发机构、省级企业技术中心、博士后创新实践基地、高新技术企业等。",
    "强纶资质,专精特新小巨人,高新技术企业,知识产权示范企业,荣誉证书",
    "honors.html")
 + header('about.html')
 + crumb([("关于强纶", "about.html"), ("资质荣誉", None)])
 + page_hero("05", "HONORS", "资质荣誉",
             "资质不是墙上的纸，<em>是实力的底气</em>",
             "从标准化技术委员单位到省级新型研发机构，公司在技术、知识产权与行业话语权上持续积累。", bg="img/h15-honor2.webp")
 + f"""<section class="sec"><div class="wrap">{anav(4)}
  <!-- 2026.12.02 甲方8.0 第8条：数量按客户口径（国家级 5、省级 9、市级 10）；不再文字罗列，改为挑选证书图片展示 -->
  <div class="hon3">
    <div class="card rv"><span class="n">5</span><h3>国家级</h3></div>
    <div class="card rv d1"><span class="n">9</span><h3>省级</h3></div>
    <div class="card rv d2"><span class="n">10</span><h3>市级</h3></div>
  </div>
  {hon_gal}
  <div class="note" style="margin-top:44px"><b>证书原件</b>：完整资质证书与认证文件可在来访交流时查阅。</div>
</div></section>"""
 + ENDCTA + footer())

# ───────────────────────────── 6. 企业文化与社会责任
# 2026.12.02 甲方8.0 第9条：企业文化与社会责任、投资者关系两页去掉（旧链接 301 到企业简介）
