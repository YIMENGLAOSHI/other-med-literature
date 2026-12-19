# RNF115 缺失抑制自噬体成熟与胃癌生长（*Cell Death & Disease*，2020）
证据基础：全文（*Cell Death & Disease*，2020;11:810；DOI: 10.1038/s41419-020-03011-w）

## 第二遍：证据强度、偏倚与结论边界

### "E3 泛素连接酶"这一身份被作者自己的数据悬空

全文的机制句在 Abstract、Results 小节标题与 Discussion 第一段出现三次："RNF115 interacts with STX17 and enhances its stability, which is essential for autophagosome maturation"。但 Supplementary Fig. S5 的结果是 "RNF115 did not signiﬁcantly affect either ubk48-linked or ubk63-linked STX17 polyubiquitination levels"，紧接着一句 "implying that another mechanism may be involved in the downregulation of STX17 in the RNF115-silenced cells"。也就是说：RNF115 被 Introduction 定义为 E3 连接酶（以 Rabring7 的文献为据），却没有任何证据显示其连接酶活性参与 STX17 的稳定。缺的三样实验都很直接——RING 结构域催化失活突变体能否挽救 STX17 水平、体外泛素化反应、以及两蛋白结合的结构域定位（Fig. 4a–d 全部是过表达共转染加 GFP-TRAP，没有纯化蛋白的结合实验，也没有内源蛋白的 reciprocal IP）。没有这些，"E3 通过稳定 STX17 促进融合"一句里的两个动词都只是推断。

### 自噬阻断与肿瘤抑制是两条平行观察，中间没有桥

Fig. 5 的四个表型（活力、克隆形成、皮下荷瘤、腹腔种植）一律只比较 pLVX-shcontrol 与 pLVX-shRNF115。全文没有任何能检验"抑瘤经由自噬"的实验：没有在敲低细胞中回补 STX17 观察肿瘤是否重新生长，没有用 ATG5/ATG7 敲低制造"自噬受阻而 RNF115 完整"的对照，也没有用自噬抑制剂处理对照细胞看能否复制表型。Discussion 自己写 "This phenomenon may be related to the blockade of autophagy"，末段又写 "The relationship between autophagy and tumor growth and metastasis regulated by RNF115 requires further elucidation"——两处都承认了缺口，但 Abstract 的 "RNF115 inactivation inhibits the tumorigenesis and metastasis" 不带任何限定。还有一条不该忽略的替代路径：Introduction 引用文献指出 RNF115 调控 EGFR 的内体分选、敲低后多泡体数目下降，并参与 HIV-1 的溶酶体降解；敲低它完全可能经内体/膜运输而非自噬影响增殖，作者未做任何区分实验。

### "tumorigenesis" 与 "metastasis" 对应的不是这两个过程

皮下注射已建系的 BGC823（Fig. 5d, e）测的是异种移植成瘤与生长，不是 tumorigenesis（正常细胞起始转化）；腹腔注射后计数腹膜结节（Fig. 5f）测的是腹腔内种植与定植，作者在 Results 末句自己写作 "might prevent peritoneal homing of gastric cancer cells and growth of metastatic nodules"。"Homing" 与 metastasis 之间差三步：原发灶侵袭、进入循环、远处外渗。以腹腔注射绕过前三步，得到的结节数不能作为转移能力的证据。标题与摘要却用 "metastasis" 收束。这个用词差异不是修辞问题——它决定了读者会把结论读成"RNF115 是胃癌转移驱动基因"，而实验只支持"腹腔接种后定植减少"。

### 临床相关性只有方向，没有效应量

临床段共四句：GEPIA 显示胃癌组织 RNF115 mRNA 高于正常人群（Supplementary Fig. S6a）；Kaplan–Meier Plotter 分析 "876 patients" 得 "Low levels of RNF115 mRNA correlated with better overall survival"（S6b）；STX17 趋势相似（S6c, d）；两者表达正相关（S6e）；组织芯片免疫组化显示 "moderate or high expression levels in most gastric adenocarcinoma cells"、"mainly located in the cell cytoplasm of the mucosa gland"、"diffuse expression pattern"（S6f）。四句里没有 HR、没有 95% CI、没有截点定义、没有分期/年龄/治疗的多因素校正，也没有免疫组化的例数、评分者与一致性。Discussion 由此写到 "may be a potential independent prognostic factor"——"independent" 在没有多因素模型时无法成立；"potential" 一词救不了它，因为该句的主语是"表达量"，而不是"某个待检验的假设"。

### 三套实验系统之间没有一致性检验

机制主体用 HeLa（宫颈癌）与 HEK293T，胃癌只用 BGC823 一个细胞系，临床相关性用公共数据库的胃腺癌队列。三者之间没有一处交叉验证：没有在 BGC823 中测 STX17 的周转，没有在胃癌组织里看 RNF115 与 STX17 蛋白是否同步，也没有解释为何用 HeLa 而非胃癌细胞做融合实验。Introduction 已指出 RNF115 在 ERα 阳性乳腺癌中促增殖，提示功能可能细胞类型依赖；既有这层提示，把 HeLa 的融合表型平移到胃癌就更需要一步验证，而不是默认成立。

### 外部效度：一个细胞系、一种小鼠、一个方向

体内数据全部来自 8 周龄雄性 BALB/c 裸鼠、n = 6、单一接种量、19 天与 28 天两个终点。没有免疫健全小鼠，因此无法评估宿主免疫对 RNF115 敲低肿瘤的影响（裸鼠缺 T 细胞，而自噬与抗原呈递相关，这一点并非无关）；没有患者来源异种移植；没有胃原位模型。更关键的是缺一个安全性方向的对照：敲低 RNF115 对人正常胃上皮细胞有何影响，全文完全没有数据。若要写成"潜在治疗靶点"，靶点在正常组织中的功能是必须先回答的问题。

### 无法核实（需补充材料）

RNF115 敲低对正常人胃上皮细胞的影响；STX17 回补能否逆转荷瘤与种植表型；RING 突变体的功能实验；内源蛋白的 reciprocal 共免疫沉淀；GEPIA 比较的样本数与统计量；KM 分析的截点、HR 与校正变量；组织芯片的来源、例数、伦理批件；EGFR 内体分选通路是否参与表型——以上均无数据，本批判无法核实。

DeepSeek
