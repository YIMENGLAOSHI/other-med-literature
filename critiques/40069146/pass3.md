# 肝细胞 SR-A3 经抑制 XIAP 介导的 PTEN 降解压制 AKT 激活，从而对抗 MAFLD（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-57585-0）

## 第三遍：写作、报告规范与可复现性

### 两套疾病命名在同一条时间线上并行

标题与摘要一律用 MAFLD，Methods 的入组却写"Patients who met the diagnostic criteria of the updated NAFLD guidelines"，Fig. 1a–d 的子组来自 GSE126848 的 MAFL/MASH，图注又把"NASH"与"MASH"放在同一句里（"Volcano plots of hepatic gene expressions in MAFL vs NC (b), NASH, MASH vs NC (c)"）。MAFLD 与 NAFLD 是两套形式不同的定义（前者要求代谢异常标准，不设饮酒量硬门槛），作者既未说明为何沿用 NAFLD 的入组标准，也未说明两套命名在本文中是否等同。对一篇以人群相关性为起点的论文，这不是措辞问题，而是暴露定义的问题。

### 图号与组名出现硬性错位

正文写"principal component analysis (PCA) showed a distinct separation (Fig. 2o)"，而图注把 PCA 标为 (q)，(o) 是 ALT/AST；同段前一句又把肝重比与油红 O 定量一并指为"Fig. 2m–p"，区间跨越了 PCA 的位置。Fig. 1j 的图注在描述仓鼠三组时写成"(WT/CD: n = 7; WT/HFHCD: n = 7; ob/ob: n = 8)"——这两行讲的是仓鼠 CD、HFHCD 与 MCDD 三组，第三个标签却落到"ob/ob"（小鼠基因型），读者据此会以为仓鼠里也有 ob/ob。这类错位不影响统计，却直接影响读者复算。

### 差异基因数目前后差一个量级

Results 先写"HFHCD-fed for 8 weeks. A total of 219 differential expression genes (DEGs) were measured (Fig. S5a)"，几十行后又写"a total of 1169 and 2570 DEGs were measured, of which 329 overlapped (Fig. 4a)"，两处指的是同一批 HFHCD 肝脏 RNA-seq。若 219 是"上调且聚在糖代谢"的子集，应当写明；若不写明，读者只能认为同一比较给出两个不同的事件数。配合前文 0.264 的 log2FC 门槛，这一处最容易被后续综述错误引用。

### 图注是唯一的方法学索引，却不总是自洽

Fig. 5b 的正文写"hSr-a3 was exponentially expressed in the hSR-A3 AAV8-injected hamsters"。"exponentially"在 qPCR 相对定量里没有定义，推测作者想表达"高出数个数量级"，但 AAV8 过表达的实测倍数正是读者判断是否生理相关（以及是否可能触发未折叠蛋白反应）的关键，文中未给数值。类似的措辞问题还有 Fig. 5 的"p-values are shown on the right"，免疫印迹的 n 在一处写 n=4、另一处写 n=3，均无解释。

### 数据与材料：本批中少见的完整

Data availability 明确给出 RNA-seq 的 GSE289495 与脂质组的 OMIX009203（附 ngdc 预览链接），并声明 Source Data 随文提供；这在同类代谢论文里属于较好水平。缺的是原始免疫印迹膜图、流式原始文件与油红 O 的图像分析参数（阈值、视野数、是否盲法）。伦理信息齐全：人体研究经中国医科大学附属盛京医院医学伦理委员会批准（2023PS913K），动物实验经北京大学实验动物伦理委员会批准（LA2021334），并写明遵循 AVMA 安乐死指南与赫尔辛基宣言——这两条在本批判可及的文本中可核实，值得记录。

### 报告规范的缺口集中在"如何随机、如何判读"

Methods 只对药物实验写了"randomly assigned"，对 CRISPR 品系建立、AAV8 注射分组、以及组织学定量是否盲法均未描述；ARRIVE 要求的样本量依据、排除标准、饲养与福利细节、以及主要结局的预设均缺。Nature Communications 附有 Reporting Summary，但正文本身没有把这些要素落成可读的句子，读者必须依赖外部文件。

## 版本与同行评审状态

所据文本为 PMC 全文 HTML，对应 *Nature Communications* 的期刊版本。文本末段明确写有"Peer review information: Nature Communications thanks Liang Guo and the other anonymous reviewer(s) … A peer review file is available"，即该刊确有一份公开的审稿文件，但本批判可及的文本中没有收录其内容，因此审稿轮次、各轮意见与作者答复的具体内容无法核实；审稿人除 Liang Guo 外的身份亦无法核实。文中未见预印本声明，也未见更正（Correction）、编辑关注或撤稿记录；这些状态无法从本文本确认。期刊分区与影响因子不在批判范围内，无法核实。

DeepSeek
