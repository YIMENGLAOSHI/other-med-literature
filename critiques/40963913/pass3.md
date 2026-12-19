# 巨噬细胞来源 KIF13B 与 USP9X 结合、稳定 TFEB 从而减轻腹主动脉瘤（*Theranostics*，2025）
证据基础：全文（*Theranostics*，2025；DOI: 10.7150/thno.118958）

## 第三遍：写作、报告规范与可复现性

### 同一张图注里荧光通道自相矛盾

Fig. 1C 的图注写 "co-localized immunofluorescence staining depict α-SMA (green), CD68 (grey), and KIF13B (red)"；Fig. 1F 的图注写 "α-SMA (green), CD68 (red), and KIF13B (red)"。同一张图里 CD68 一处标灰、一处标红，KIF13B 两处都标红，读者无法判断"绿色通道留给 α-SMA 还是留给三标叠加"、CD68 与 KIF13B 是否在同一通道。三色以上免疫荧光最怕通道混淆，因为共定位的结论完全依赖通道归属。Fig. 1H 又重复了 CD68 (red) + KIF13B (red) 的写法。这类错误不需要补实验，只需核对一次原图。

### 统计段落与图注对不上

正文 Statistical analysis 写多组比较用 "one-way ANOVA analyses ... or two-way ANOVA analyses ... followed by Tukey post hoc tests (equal variance)"，而同段的非参数部分写 "Kruskal-Wallis test and Bonferroni post hoc test"；图注里则大量出现 "one-way ANOVA with Bonferroni post-hoc tests"（Fig. 4A–E、Fig. 5A、Fig. 8I–J）。Tukey 与 Bonferroni 是两种不同的校正，前者控制所有两两比较的家庭错误率、后者更保守；读者无法知道某个三组比较到底用了哪一个。另有一处方法学上的不匹配：Kruskal-Wallis 之后的标准做法是 Dunn 检验，文中写 "Bonferroni post hoc"，未说明是对秩和做 Bonferroni 还是对 Mann-Whitney 的 P 值做 Bonferroni。

### 没有数据可得性声明，自家测序也没有登录号

全文没有 "Data availability" 小节。文中的 GEO 编号（GSE57691、GSE265897、GSE51228）都是引用他人数据；本研究自己产生的数据——BMDM 的批量 RNA-seq（Fig. 5A，n = 3/组）、主动脉的单细胞 RNA-seq（Fig. 3A，WT 与 KO 各一个池化样本）、蛋白组学与共免疫沉淀的原始膜——都没有任何登录号或补充文件编号。Theranostics 对数据可得性有明确要求，这一项的缺失使"451 个差异基因""九个细胞簇"这类数字无法被外部复核；对一篇以多组学交叉筛选（转录组 ∩ 人类 AAA 组织 → 六个 DUB → HDOCK 预测）定位 USP9X 的论文，筛选过程的原始数据尤其关键。

### 人体伦理只有机构名

人体部分写 "approved by the Medical Ethics Committee of Beijing Anzhen Hospital (Beijing, China)"，有知情同意的说明，但没有批准号或批准日期；动物部分反而给了完整编号（Peking University，Protocol LA2023460）。同一篇论文里两种披露标准不一致，读者会自然追问人体样本的审批是否也有编号、是否存在样本二次使用的问题。对仅六例、且涉及手术切除组织的研究，这一项不难补。

### ARRIVE 与手术模型报告项

动物实验的核心条目多数给出：种系与周龄、性别（8 周龄雄性）、饲养条件、基因型构建方式、模型类型。缺的是：每组的样本量依据（n = 14/15、17/14、9/10/10、10/10、5/5 这些数字从何而来）、随机化（PPE 灌注与 ANG II 泵植入是否随机、由谁分组）、盲法（直径测量、组织学评分、免疫荧光定量是否盲法）、排除标准（死亡动物如何计入）、人道终点。BMT 实验还需要报告照射剂量、移植细胞数与植入效率验证——这些在正文中都没有，只在 Fig. 8A 的示意图里给了流程。

### 命名与术语不统一

条件敲除小鼠在正文里写作 "Kif13bf/fLyz2-Cre"、"Lyz2Kif13bf/f"、"Lyz2CreKif13bf/f" 三种形式（摘要用第二种，Methods 用第一、三种，Fig. 4 图注用第三种），VSMC 特异株写作 "Kif13bf/fSm22-Cre" 与 "Sm22αCreKif13bf/f"。Cre 品系的来源写作 "provided as a gift from Prof. Hongliang Li (Wuhan University)"，但没有给品系背景与回交代数。USP9X 与 Usp9x、TFEB 与 Tfeb 的人/鼠大小写规则在正文中也不统一。对读者复现品系而言，命名一致性比排版美观更重要。

## 版本与同行评审状态

本文本取自 PMC 收录的 *Theranostics* 全文 HTML（2025；DOI 10.7150/thno.118958），含 Introduction/Methods/Results/Discussion 四段式结构与 Supplementary Material 链接，末段为参考文献。文本内没有随文公开的评审历史、审稿轮次、审稿人意见或作者回复；Theranostics（Ivyspring）不公开评审记录，故评审轮次与审稿人身份无法核实。是否先发预印本、是否存在更正（Correction）或撤稿，文本内均无记录，无法核实。可确认的是：文章为 2025 年新刊文献，正文含 8 张主图与补充表（Table S1、S2 被正文引用但未随文本提供），补充材料的具体清单在本批判可及的文本中不完整。期刊分区与影响因子本批判不作判断。

DeepSeek
