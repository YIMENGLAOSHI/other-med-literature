# IgG Fc 亲和配体及其在抗体相关药物递送中的应用（*Pharmaceutics*，2023）
证据基础：全文（*Pharmaceutics*，2023；DOI: 10.3390/pharmaceutics15010187）

## 第三遍：写作、报告规范与可复现性

### 摘要与结论对同一属性给出相反判断

摘要的措辞已在前文引用时提到，这里只比较两个句子的落点：摘要说 Fc 亲和配体具备"favorable toxicity and immunogenicity profiles"，并用"Given..."把它当作推论的前提；结论说"some problems remain, such as the uncertainty about the stability and safety of this affinity system application in vivo"。前者是既成事实，后者是未知数。

这种反差不是视角差异，而是同一份文本内部的事实陈述冲突：若安全性尚不确定，摘要不能用它作为"Fc 亲和配体已在递送中获得应用"的理由。期刊的报告规范（无论是 ICMJE 还是 COPE）都要求摘要与正文的结论一致，此处需要作者择一。

### 术语在三个词之间滑动，单位写法也不统一

同一批分子在文中先后被称为"IgG affinity ligands"（标题）、"IgG Fc affinity proteins"（第一节）、"Fc affinity ligands"、"affinity motif"（图 2、图 3 图注）与"Fc-binding moieties"。五个称法指向同一类实体，但没有一处交代它们是否等价。

单位写法更不一致：表 1 中 Protein A 写"7.14 × 10−7 M"、Protein G 写"1.49 × 10−8 M"、Z domain 写"1 × 10−9 M"，而 RRGW 写"0.5 × 10−9 M"、Z38 写"2 × 10−8 M"、Ligand 22/8 写"0.714 × 10−5 M"。同一列里混用"x × 10−n"与"0.x × 10−n"两种规范，有效数字从一位到三位不等。对一张以数值排序供选型用的表，这种写法会干扰目视比较。

一个更实质的术语问题在第五节：表 1 把配体写作"HWRGWV"（六肽），第五节叙述 Dostalova 等的工作时写作"the affinity heptapeptide HWRGWVC"（七肽）。同一个配体在同一篇文本里长度不同，读者无法判断是表 1 漏了末端残基，还是正文把序列拼错。

### "protein L" 与乙肝表面抗原被写成了同一个东西

第五节的句子是："Bionanocapsules (BNCs) are hollow nanoparticles composed of protein L (the hepatitis B virus surface antigen) that have a specific affinity for human hepatocytes and are a safe DDS."

乙肝病毒的 L 蛋白（large surface protein）与细菌的 protein L（一种可与抗体可变区结合的免疫球蛋白结合蛋白）是两个完全不同的分子。在一篇通篇讨论 protein A、protein G 这类细菌 IgG 结合蛋白的综述里，把乙肝 L 蛋白写成"protein L"，会造成实质性的概念混淆：读者会以为 BNC 本身就带抗体结合能力，从而误解图 5b 中 ZZ 结构域被引入的必要性。同一节的"∼30 nm bionanocapsule (ZZ-BNC)"与"anti-human the EGFR antibody"（词序错乱）也说明这段的校对没有完成。

### 图全部是转载，图注与正文的对应需要靠猜

图 1 至图 5 均标注"Reproduced with permission from Ref. [..]"，没有一幅是作者自绘。这在综述中属常规做法，但带来两个可核查的问题。第一，图 2 的图注写"Reproduced with permission from Ref. [46]. Copyright 2019 Acta Biomaterialia"，把期刊名写进了授权说明，而正文引用 [46] 时只写"Liu et al. [46] designed an injectable gel"；读者无法从图注判断 [46] 与文中"pG_EAK/EAK"是否为同一工作。第二，图 5 的图注提到"a-hEGFR-ZZBNC"，而正文对应的段落写的是"anti-human the EGFR antibody recognizing EGFRvIII"——一个是泛 EGFR，一个是 EGFRvIII，图与文是否为同一实验需要回原文核对。

由于图是转载且未附原始图注的统计信息，本文无法通过图判断任何一项定量结论。这对一篇以"示意"为主的综述尚可接受，但它意味着读者的所有定量理解都必须来自正文，而正文的定量信息在前两遍已列出，密度很低。

### 数据可得性、资助与利益冲突

三项声明分别是：Institutional Review Board Statement "Not applicable"、Informed Consent Statement "Not applicable"、Data Availability Statement "Not applicable"。前两项对综述正确；第三项等于不提供任何东西——没有文献清单文件，没有表格的原始数据，没有筛选记录。资助列出五项：国家重点研发计划 2022YFC3501900、北京市自然科学基金 L222127 与 L212013、"AI + Health Collaborative Innovation Cultivation Project" Z211100003521002、国家自然科学基金 U20A20412，但未说明资助方是否参与选题与撰写。利益冲突为"authors declare no conflict of interest"，而本文主题涉及抗体纯化与偶联的产业工艺，与制药企业的关联未作说明（这一点只能记录为"未声明"，不能推断存在）。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，评审类型无法据元数据判定。所据文本为出版方 PDF：页眉为"Pharmaceutics 2023, 15, 187"并带页码（2 of 16 至 12 of 16），首页含 Citation 块、Academic Editor（Antonio Vassallo）与 Received 6 December 2022、Revised 30 December 2022、Accepted 3 January 2023、Published 5 January 2023 四项日期，可确认为 MDPI 排版后的出版版本。值得注意的是，PDF 文本层中反复出现"Pharmaceutics 2023, 15, x FOR PEER REVIEW"这一模板页眉，且每页正文在文本层中成对重复（同一段落以不同断行出现两次），说明该 PDF 的文本层由投稿模板与排版版本叠加生成；本批判的引文已按语义去重，未改动数字与结论方向。由日期可算出从投稿到接收 28 天、接收到上线 2 天。正文未提及预印本、勘误或版本更新，是否另有更正无法从该 PDF 内确认。

### 无法核实（需补充材料）

文献检索与筛选记录；表 1 各 Kd 的测定条件与抗体亚类；表 2、表 3 的剂量、偶联比与 DAR；"nearly 7 days"半衰期的原始出处；图 2 与图 5 所转载图与正文案例是否为同一实验；HWRGWV 与 HWRGWVC 哪个是正确序列；BNC 中"protein L"的准确所指；资助方在撰写中的角色；是否存在预印本或勘误；同行评审形式与评审报告——正文与可见材料均未提供，本批判无法核实。

DeepSeek
