# SARS-CoV-2 感染与疫苗接种人群中对沙贝病毒属的广谱交叉中和抗体（*NPJ vaccines*，2024）
证据基础：全文（*NPJ vaccines*，2024；DOI: 10.1038/s41541-024-00997-8，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 同一个 IC50 区间在三处写成三个样子

摘要把 SCM12-61 的效力写成"IC50 values of 0.001–0.091 μg/mL"；结果段写成"an IC50 range of 0.001–0.0914 μg/mL"；到 Fig. 5C 又变成六株单抗对八种病毒的总体"ranged between 0.001 and 1.65 μg/mL"。三处数字都能在原始数据里自圆其说——摘要做了四舍五入，热图上限涵盖了另外五株——但没有任何一句话告诉读者这三个区间的分母不同。读者若只读摘要，会把 0.091 当成"这株抗体对所有病毒的上限"，而实际上它在某些病毒上的值接近热图上限 1.65。同类的口径漂移还有一处：筛选阶段写 116/274=42.3% 为中和阳性，后文选 33 株时又以"10 μg/mL 下中和 SARS-CoV-2"为条件，两个"中和"是否同一判据未说明。

### 图注把技术重复当成了重复实验

Fig. 1、Fig. 3B、Fig. 5B 都以一句"Data are representative of technical triplicates"承担全部重复性说明。技术三复孔只能反映加样误差，不能反映批间变异；而对血清学论文，批间变异正是判断阳性率与滴度差异是否可靠的主要依据。Fig. 2A 的广度分布只给百分比、不给人数与置信区间（例如"10.96% (8/73)"给了人数，"43.82% (39/89)"却未给区间）；Fig. 4C、4D 给了中位数与 IQR，但未写每组 n；Fig. 5A 热图注明"antibody concentration of 1 μg/mL"与"OD450 value three-fold greater than the cut-off"，判据写清了，可重复次数仍未交代。

### 样本流程缺最关键的一环：370 株单抗来自多少人

方法把单细胞分选、巢式 PCR、载体与纯化写得足够细（AbVec2.0-IGHG1、AbVec1.1-IGKC、AbVec1.1-IGLC2-XhoI 均列出），但通篇没有一句说明 370 株克隆对应多少名供者、每名供者分选到多少细胞、RT-PCR 成功率是多少。免疫学论文里这条信息决定两件事：单抗之间的克隆独立性，以及"从某个人体中分离到广谱抗体"能否被读成人群层面的频率。缺了它，Fig. 4A 的饼图就只是一个没有分母的展示。

### 术语、拼写与统计判据的混乱

正文有多处需要编辑处理的错误："pesudotyped sarbecoviruses"（Results）、"the breath of antibodies"（应为 breadth，同一处）、"remerging"（讨论）、厂商名写作"Sino Vac"（通行写法为 Sinovac）。统计判据方面，"Kolmogorov–Smirnov test was employed to assess normality"一句带过，n=25 的样本用该检验判断正态性功效极低，随后对同一批数据混用参数与非参数方法，未说明按什么规则切换；显著性符号"***P < 0.005"这一档在生物医学惯例中并不存在，且与两处图注不一致（详见第一遍的刻度对照）。此外，图 1 与图 3 的图注各自把检验方法写在末尾句，读者必须读到注释最后一行才知道星号怎么来的。

### 数据可得性与序列公开

数据可得性只有一句"The data generated and/or analysed in the current study are available from the corresponding authors on reasonable request"。对以单抗为主体的研究，最该公开的是重轻链可变区序列与表达构建，正文仅写"The antibody gene usage was determined using IgBLAST"，未给任何登录号，也未指向补充表的具体行。相比之下，病毒与变异株的序列信息做得规范（GenBank 与 GISAID 编号逐条列出，如 EPI_ISL_18727440），这一半的可复现性是达标的。补充材料共 9 张表，在 PMC 正文 HTML 中不可见，因此"Supplementary Tables 1–9"目前只是一组承诺。

### 伦理、资助与归属信息

伦理写了两套批号：邵阳市中心医院"V.1.0, 20200301"、郴州市第一人民医院"V.3.0, 2021001"，并写明每位参与者签署书面知情同意，采血 20 ml，这些是合规的。缺的是三样：受试者补偿与样本后续用途是否另行授权；正文对"All participants were routinely tested for SARS-CoV-2 ... no exposure or infection cases were reported in these cohorts"的判断依据（检测方法、时点、频次）；以及资助声明——PMC 正文 HTML 中只见 Author contributions、Data availability、Competing interests，未见 Funding 小节，利益冲突只有一句通用否认。作者贡献与五位共同第一作者的标注是完整的。

### 报告规范与流程完整性

全文未声明遵循任何报告规范，也没有样本量估算、没有入组流程图、没有预注册。观察性血清学研究常用的 STROBE 清单若随文提交，至少能逼迫作者补齐"筛查人数—排除原因—最终分析人数"这条线；本文从"73 名康复者、89 名接种者"直接跳到图 1 的滴度散点，中间没有任何人数变化。对一篇结论要用于应急策略讨论的论文，这个缺口会直接影响读者对选择偏倚方向的判断。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，期刊的同行评审类型（开放评审、单盲或未声明）在正文中也未见交代——正文没有审稿历史、没有编辑姓名、没有评审报告链接。是否存在预印本、勘误或更正，正文未提及，PMC 页面本身也未给出相关提示。可以确认的只有 DOI 10.1038/s41541-024-00997-8 与补充材料入口"The online version contains supplementary material available at 10.1038/s41541-024-00997-8"；除此之外的版本信息无法核实。

DeepSeek
