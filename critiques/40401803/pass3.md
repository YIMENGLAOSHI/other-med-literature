# 肿瘤相关巨噬细胞来源外泌体经 m6A 修饰的 FOXD1 调节 SHH 型髓母细胞瘤的免疫治疗敏感性（*Neuro-Oncology*，2025）
证据基础：全文（*Neuro-Oncology*，2025；DOI: 10.1093/neuonc/noaf123）

## 第三遍：写作、报告规范与可复现性

### 自有组学数据没有登录号

Data availability 一段写 "All data generated or analyzed during this study are included in this published article and its supplementary information files"，没有为本文新产生的 MeRIP-seq 与 RNA-seq 提交任何数据库编号。文中出现的 GSE97467（THP-1 来源外泌体 miRNA 测序）与 GSE85217（SHH-MB 生存与相关分析）都是公共数据，不是本研究的数据。以 m6A 图谱为核心卖点的论文，若差异甲基化峰、motif 富集与峰分布只能以图片形式查看，第三方无法重算峰 calling，也无法核验 FOXD1 的差异甲基化位点，这与该刊的组学数据政策不符。文中也没有提供任何分析代码或脚本。

### "Mouse Model Assay" 一节不足以支撑动物实验

整个动物方法只有两句：模型购自 Jackson（#008831），接受 STM2457 或 rAAV2/9-shFOXD1，联合抗 PD-1 或同型对照，每周 MRI 监测。缺少的必报项包括：STM2457 剂量、溶剂与给药途径；抗 PD-1 克隆号、剂量与给药间隔（正文仅在图注出现 "BIW, biweekly"）；AAV 血清型、滴度、注射体积、立体定向坐标与注射时小鼠日龄；分组随机化方法；MRI 体积测量的软件与读片盲法；人道终点与剔除标准；每组样本量的依据。按 ARRIVE 2.0 的十项核心条目衡量，本文达标的主要是"模型来源"与"伦理批准"两项。

### 伦理信息一半清楚

动物实验给了许可号（北京大学医学科学部动物关怀委员会，BCJH0201），人源部分给了伦理批号（北京大学 IRB00006761-M2023465），两位病理医师负责诊断与亚型判定，并写明用 NanoString nCounter 做分子分型。缺的是知情同意：40 例石蜡标本属回顾性材料，是否需要豁免知情、由谁批准豁免，文中未写。患者信息（年龄、性别、随访、治疗史）只写"见补充表"，正文没有给任何分布，读者无法判断这 40 例的代表性。

### 统计报告只到星号为止

统计段写 "P-value < ."，句末数值缺失，疑为 "0.05" 的排版或抽取丢失。全文没有一处给出精确 P 值、效应量或置信区间；多组比较声明使用 "Bonferroni tests"，但没有说明哪些图的比较族里包含了多少个检验，也没有说明为何 Bonferroni 只用于部分图。生存分析只给 log-rank 的星号，未给中位生存、风险人数表与风险比。Kaplan–Meier 图若没有 number at risk，读者无法判断曲线末端是否只剩一两例支撑。

### 图注与正文的口径需要统一

Fig. 1A 的四个亚型没有例数；Fig. 3 的 MeRIP-seq 没有重复数；Fig. 6B 写 "Representative MRI images obtained at day 60"，而 Fig. 6C 的时间轴从 Day 0 归一化起算，两者是否同一批动物、第 60 天是否所有组都仍有存活个体，需要说明。Fig. 6F–G 的 "each 20X field" 与图注中 "n = 6 mice" 的关系也应写明是"每鼠几个视野、统计以鼠还是以视野为 n"。这些不是措辞问题，而是让读者能把星号还原成一次具体检验的必要条件。

### 术语与写作

"knockdown"、"silencing"、"inhibition" 在描述 shFOXD1 与 STM2457 时交替使用，前者指 RNA 干扰、后者指小分子抑制，机制不同却共用同一动词。m6A 相关蛋白写作 "m6A modification-related proteins"，随后列举 METTL3/14、FTO、ALKBH5，这三种蛋白方向相反（写入与擦除），文中把它们合称后分别报告，读者容易误解为同一方向的变化。摘要与 Significance 段落有多处 "for the first time"、"novel therapeutic target" 的措辞，与数据强度的匹配度见第二遍。资助（北京市自然科学基金 7232098、7192095，北京市卫健委项目，国家自然科学基金 81972353 等）与利益冲突声明（无）都已给出，作者贡献分段详细，这部分是规范的。

## 版本与同行评审状态

本文本来自 PMC 全文 HTML，对应 *Neuro-Oncology*（Oxford University Press）在线版本；DOI 为 10.1093/neuonc/noaf123，元数据未给卷期与页码，年份只能依 DOI 后缀推为 2025，具体出版日期无法核实。评审历史、审稿轮次与审稿人身份不在文本内；该刊是否公开评审文件无法核实。是否曾以预印本发布、是否附有更正或撤稿记录，同样无法核实。可确认的结构包括 Abstract（含 Background、Methods、Results、Conclusions）、Key Points、Importance of the Study、Materials and Methods、Results、Discussion、Funding、Conflict of interest statement、Authorship statement 与 Data availability 各节。

DeepSeek
