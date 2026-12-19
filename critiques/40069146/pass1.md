# 肝细胞 SR-A3 经抑制 XIAP 介导的 PTEN 降解压制 AKT 激活，从而对抗 MAFLD（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-57585-0）

## 第一遍：研究方法与统计

### 五例"正常对照"的来历没有交代

Methods 只写"共 24 例分为 NC（n = 5）与 NAFLD（n = 19）"，未说明这 5 份正常肝组织从何而来：活体供肝弃用段、血管瘤旁切缘，还是体检穿刺？这一句决定 Fig. 1f–h 的比较是否成立。活检确诊的 MAFLD 患者多伴中心性肥胖与糖代谢异常，若对照来自择期手术的切缘，两组在年龄、BMI、用药上的差异会直接写进 SR-A3 的表达差里，而全文没有给出任何一张基线表。更麻烦的是三套 n 指向不同子集：Fig. 1f 的 HE 与油红 O 只用 NC 3 例、MAFLD 7 例，IHC 用 5 与 19，Fig. 1h 的 mRNA 写"same individuals in (f)"，读者无法判断 3、5、7、19 之间是什么关系，也无法知道为何染色与定量用了不同的例数。

### 性别只在一半实验里被当成变量

Results 明确写到雌性 SR-A3−/− 仓鼠在普通饲料下"only displayed higher plasma TG"，HFHCD 下"did not affect plasma TG, TC, and NEFA"，肝内也"no obvious lipid accumulation and fibrosis"；可几乎所有机制实验（RNA-seq、AAV8 回补、药物干预、免疫印迹）都只用雄性。作者在同一段里既写"sex-independent manner"（针对糖耐量与胰岛素敏感性），又承认雌性肝脂与纤维化不受影响，两句话指向相反的概括层级。摘要则完全不提性别，用"Genetic inhibition of SR-A3 in hamsters elicits hyperlipidemia, hyperglycemia, insulin resistance, and hepatic steatosis"一句覆盖全部。

### 通路是从十五个候选里挑出来的

肝脏转录组每组只有 3 只（CD）与 5 只（HFHCD），差异基因的筛选阈值是校正 P < 0.05 且 |log2FC| > 0.264，约合 1.2 倍变化——这是一个极宽的闸门，直接导致 1169 与 2570 个 DEG。随后作者在"top 15 pathways"里取 PI3K-AKT，再用 STRING 互作网络从候选里挑出 XIAP/PTEN 作为"potential intermediate linkers"。这是连续三次事后筛选（阈值放宽→通路挑选→网络挑选），全程没有置换检验、没有独立队列复核、没有预设假设。以 3 只与 5 只动物支撑的通路富集，本身的可重复性就很低。

### 同一张图里的 n 不统一，且无一处说明为何不同

Fig. 2 图注里 b–f、i、m–p 都是 n = 7/组，g 是 n = 6，j 是 n = 5，k、l 是 n = 6，h 是 WT 5 对 KO 7，r 是 WT 4 对 KO 3，u 是 WT 7 对 KO 8。同一批动物在同一时点取材，却出现 5、6、7、8 四种样本量，而正文没有一句解释脱落、凝血、溶血或技术失败。脂质组只有 3 例对 3 例（PCA）与 4 对 3（差异脂质），这个量级做 PCA 分离与脂种排序，结论对单个样本的依赖极大。

### 统计描述停在星号，且没有跨图的多重性概念

Methods 的"Quantification and statistical analysis"只说明 Shapiro-Wilk 检验后选 t 检验或 Mann-Whitney、多组用 one-way ANOVA、含时间因素用 two-way ANOVA，软件为 GraphPad Prism 9.0，显著性以 *、**、*** 表示。全文没有效应量、没有置信区间，也没有说明细胞实验里 "three independent experiments" 的 n 是独立转染次数还是独立传代批次。Fig. 1–7 合计上百个比较，没有任何跨图或跨终点的校正说明。

### AAV8 与药物实验各缺一个关键臂

AAV8 过表达只在 WT 仓鼠上做（1×10^13 vg/kg，颈静脉），没有在 SR-A3−/− 背景上回补，因此"恢复肝内 SR-A3 即可逆转缺失表型"这一因果环节并未被直接检验。药物实验（OB 30 mg/kg、ezetimibe 2 mg/kg）是与 HFHCD 同时开始的 4 周灌胃，属同步干预而非"已形成脂肪肝后的治疗"，摘要与讨论的"完全纠正"与这一时序不符。两组实验都没有报告摄食量与配对喂养，因此体重、肝重、肝脂的组间差无法与进食量差分离。

DeepSeek
