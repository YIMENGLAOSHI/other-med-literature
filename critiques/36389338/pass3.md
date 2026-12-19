# LncRNA KCNQ1OT1 通过 miR-491-5p/TPX2-RNF2 轴增强肺鳞癌细胞放疗抵抗（*Journal of Thoracic Disease*，2022）
证据基础：全文（*Journal of Thoracic Disease*，2022；DOI: 10.21037/jtd-22-1261，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 引用了两篇被撤稿的文献作为机制依据

参考文献 68（Gong 等，miR-491-5p 抑制 NSCLC 增殖与侵袭）在文末列表中明确标注"[ Retracted ]"，而正文正是用它支撑"miR-491-5p 在 NSCLC 中作为抑癌因子"这一关键前提。参考文献 41 的标题本身是"Retraction Note to: LncRNA SNHG12 regulates the radiosensitivity of cervical cancer…"，即一篇撤稿声明，却被列在"lncRNAs are involved in regulating the radiosensitivity of tumors"这一句之后作为证据。以撤稿文献支撑立论，是报告规范层面的硬伤：要么作者未核对文献状态，要么明知而仍引。无论哪种，都使读者对整条"lncRNA 调控放疗敏感性"的背景叙述打折扣。

### 引言里出现方向相反的句子

`Introduction` 结尾处写"Therefore, how to improve the radioresistance of LUSC cells has become a new approach and strategy for LUSC treatment."本文的立论是"降低放疗抵抗、提高放射敏感性"，此处却写"improve the radioresistance"（提高放疗抵抗），方向与全文相反。同一段前文还写"Radiation-sensitive patients means that when radiation doses are limited to levels that maximize therapeutic effects…the irradiated normal tissues of patients can resist permanent damage"，把"放射敏感患者"定义成"正常组织能抵抗损伤"，概念也被写混。引言是读者建立框架的地方，这类方向性错误比数据错误更容易误导。

### 摘要把 RIP 的全称写错

摘要 Methods 写"the luciferase reporter and radioimmunoprecipitation (RIP) assays"。RIP 在本文语境中是 RNA immunoprecipitation（RNA 免疫沉淀），而 radioimmunoprecipitation 是放射免疫沉淀，属完全不同的技术。方法节标题写的是"Anti-AGO2 radioimmunoprecipitation (RIP) assay"，错误被沿用了两次。同类问题还有"6 Mv X-rays"（应为 MV）与"methyl thiazolyl tetrazolium (MTT)"（MTT 的规范全称是 3-(4,5-dimethylthiazol-2-yl)-2,5-diphenyltetrazolium bromide）。技术名称的准确度直接影响他人检索与复制。

### 引物表与图注的信息不完整

Table 1 列出 GAPDH、KCNQ1OT1、U6、miR-491-5p 四对引物，但 KCNQ1OT1 一行把"Reverse"排在"Forward"之前，与其余三行的顺序相反；表中没有扩增子长度、退火温度与循环数，也没有说明 miR-491-5p 的反向引物"GTGCAGGGTCCGAGGT"是否为通用反向引物。U6 作为 miR 的内参、GAPDH 作为 lncRNA 的内参，这一选择本身合理，但文中未说明内参稳定性是否经过验证。图注方面，Figure 1 只给"*, P<0.05"，Figure 3 给三档星号，Figure 5、Figure 6 又改用"#"与"##"，符号体系不统一，且没有一处说明误差棒代表 SD 还是 SEM、每组 n 是 3 个复孔还是 3 次独立实验。

### 报告规范、伦理与数据可得性

Introduction 末写"We present the following article in accordance with the MDAR reporting checklist"，Supplementary 重复了同一句。MDAR 要求列出抗体货号与稀释比、细胞系来源与鉴定、试剂批号、以及"实验重复"的具体含义，本文在抗体（Bax 5023、Bcl2 ab196495、cleaved caspase-3 9664、TPX2 ab32795、RNF2 ab101273、β-actin ab179467）与部分试剂货号上做得不错，但缺细胞系鉴定与支原体检测、缺 siRNA 序列、缺"3 replications"与"biologically repeated in triplicate"两句的区别说明。Ethical Statement 只有一句"the authors are accountable for all aspects of the work"，没有伦理审批号，也没有说明细胞实验是否需要审批（通常不需要，但应说明细胞来源合规）。Data Sharing Statement 只有一条指向 jtd.amegroups.com 的链接，没有实质内容；Supplementary 一栏同样只有"The article's supplementary files as"这半句，正文与补充材料在此处都是空的。

### 时间线透露的写作仓促

全文 2022 年发表，参考文献 41（2022 年撤稿声明）与 43（2021 年）、29（2022 年）均已收入，说明文献更新到 2022 年；但引言引用的 NSCLC 放疗比例"60–70%"与"more than half of newly diagnosed cancer patients require radiation therapy"两句相邻出现，口径不一。讨论中"we proved that TPX2 and RNF2 might be the potential target genes"一句，"proved"与"might be"在同一句里冲突，属典型的成稿未通读。这类矛盾在方法、结果、讨论三部分各出现若干处，说明终稿缺少一次统一的语言与逻辑校对。

更值得注意的是全文的因果动词密度：结果小节标题从"was highly expressed"逐步升级为"significantly repressed""suppressed radioresistance and induced the apoptosis""markedly prevented…by targeting miR-491-5p"，到结论段变成"could markedly induce"。这一路升级并不是随数据累积而发生的，而是随章节推进而发生的——结果部分的开头几节还保留描述性表述，越往后措辞越强。读者若只读摘要与结论，得到的印象会明显强于方法节能支持的强度。

### 无法核实（需补充材料）

MDAR 清单的实际填写内容；细胞系鉴定与支原体检测记录；siRNA 与 mimic 序列；引物的扩增效率与退火条件；图注中误差棒定义与每组 n；数据共享的具体内容；撤稿文献 68 与撤稿声明 41 是否在审稿中被指出——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据无 peer_reviewed 字段；所据文本为 PMC 正文 HTML，不含出版方 PDF 的页码与页眉页脚，无法据版式判断其为出版定稿或接收稿。正文未交代期刊的同行评审类型（开放评审、单盲或未声明），文末"(English Language Editor: C. Betlazar-Maseh)"一行说明至少经过语言编辑与编辑加工。全文未见预印本声明、勘误、更正或版本更新记录；Supplementary 与 Data Sharing Statement 均只有链接而无内容。参考文献中两篇被撤稿文献是否在发表后引发更正，无法核实。

DeepSeek
