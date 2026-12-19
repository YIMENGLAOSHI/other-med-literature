# 癌睾抗原 MAGE-C2 结合 Rbx1 并抑制泛素连接酶介导的 cyclin E 降解（*Oncotarget*，2015）
证据基础：全文（*Oncotarget*，2015；DOI: 10.18632/oncotarget.5973）

## 第一遍：研究方法与统计

### 重复性只有一句笼统说明，关键图没有 n

Methods 的统计一节写 "All the experiments were repeated at least twice or three times."，这是全文对重复性的唯一交代。"at least twice or three times" 覆盖不了差异：两次与三次在小样本下的推断能力完全不同，而哪一张图做了几次、每次的独立转染是哪一天，文中一概未写。免疫共沉淀（Fig. 1A、1B、1F）、GST pull-down（1C、1D）、PLA（1E）、泛素化（3A、3B）、CHX（4D）这些承载核心结论的面板，全部只呈现一张代表性印迹，没有独立重复次数，也没有灰度定量与统计。以 Fig. 1B 为例，"MAGE-C2 binds to Cullin 1 and Fbw7, but not Skp1 or Skp2" 这一条阴性—阳性并存的结论，靠的是第 6、7、10 泳道有条带、第 8、9 泳道没有，而"没有"既可能是真阴性，也可能是转染效率或转膜问题。

### 三复孔被当作独立重复写进图注

Fig. 6A 的图注写 "The mean and standard deviation of triplicate measurements are shown"，Fig. 6E 同样写 "triplicate measurements"。3H-胸腺嘧啶掺入实验中，三复孔来自同一次转染、同一批细胞、同一块 96 孔板，反映的是加样与计数误差，不是生物学变异。以复孔为 n 做 t 检验，标准误会被系统性低估；而 Fig. 6A 同时在 HEK293T、SW480、HeLa、MCF7 四株细胞上做同一实验，若四次转染是独立进行的，正确的 n 应是四（细胞株）或每次独立转染的次数，而非三（孔）。文中没有区分这两个层次。

### H-score 是半定量等级，却用 Pearson 相关

Fig. 7D 用 "Pearson correlation test" 分析 32 例黑色素瘤中 MAGE-C2 与 cyclin E 的 H-score 关系。H-score 由染色强度（0–3）与阳性比例相乘得到，本质是等级—比例的复合评分，既非等距也非正态；Pearson 相关系数假设双变量近似正态、关系线性、且对离群点敏感。评分还经过分级（weak ≤100、moderate 100–200、strong ≥200），分级本身会进一步压缩变异。在这种数据上用 Pearson，得到的 r 与 P 都不能按常规解释。同一张图还要回答"瘤内 cyclin E 是否高于 MAGE-C2 阴性者"（Fig. 7B、7C），文中同样只用 t 检验，未用秩和检验。

### 四十例中八例被排除，排除发生在看到染色之后

Results 写 "Owing to much melanin distributing in 8 tissues, only 32 out of 40 samples were suitable for analysis"。黑色素干扰判读是真实的实验困难，但排除发生在切片已染、已观察之后，且没有列出被排除样本的编号、没有比较被排除者与纳入者的基线（分期、部位、MAGE-C2 表达倾向）。若色素重的标本恰好来自某一类病变（如色素深的原发灶），32 例就不再是 40 例的随机子集。文中也没有说明这 32 例是组织芯片上的连续样本还是挑选后的样本。

### 泛素化的关键面板既无定量也无统计

Results 对 Fig. 3 的描述是 "We observed that transfection with GFP-MAGE-C2 significantly reduced the amount of ubiquitylation of cyclin E compared to transfection with GFP (Figure 3A and 3B)"。这里的 "significantly" 没有对应的统计量：没有灰度定量、没有独立重复次数、没有 P 值，图注只写了转染、36 小时、MG132 20 µM 处理 8 小时、IP 与 IB 抗体。泛素化印迹是弥散的高分子量拖尾，其强度对裂解、IP 效率与曝光都极敏感，单张印迹上的"减弱"在方法学上属于提示性观察。这是全文因果链的第一环，却是定量最薄的一环。

### 两个细胞周期实验用了不同的细胞与不同的时点

Fig. 5A 用稳定过表达 MAGE-C2 的 B16（小鼠黑色素瘤）细胞，lovastatin 20 µM 同步 34 小时，加 2 mM 甲羟戊酸后在第 8、12、16 小时取样，报告 16 小时时 "27.49 ± 2.00% of B16-MAGE-C2 cells entered S phase, while only 5.94 ± 0.78% of B16-GFP cells were in S phase"。Fig. 5B 改用 A375（人黑色素瘤）加 siRNA，在第 12、18 小时取样，报告 51.32 ± 5.68% 对 63.51 ± 5.90%。两组的细胞来源、物种、扰动方式、取样时点都不同，无法互相校验；更关键的是 B16-GFP 对照在 16 小时只有 5.94% 进入 S 期，说明同步释放本身几乎没有发生，此时"实验组 27.49%"更像同步失败程度的差异而非 G1-S 转换速度的差异。文中没有给同步效率（G1 期比例）与细胞存活率。

### CHX 实验只给了"半衰期缩短"，没给半衰期

Fig. 4D 的图注写 "cells were treated with vehicle (DMSO) or MG132 (20 μM) for 8 h before addition of CHX (50 μg/ml). Cells were harvested for Western blotting at the indicated time. The results were plotted after quantitation (right)"。正文只写 "ablation of MAGE-C2 in A375 cells shortened the half-life of cyclin E protein, and this process was blocked by MG132 treatment"，没有给出两个半衰期的具体数值、没有给拟合方法、没有给每个时点的重复数，也没有说明"indicated time"到底是哪几个时点。半衰期是这条结论的唯一量化对象，缺它就只剩"带条衰减更快"的目测。

### 全部为细胞学终点，没有动物实验

本文没有移植瘤、没有原位模型、没有转移实验，也没有患者来源类器官。支持 "MAGE-C2 may play an oncogenic activity" 的证据是四株细胞的增殖读数、两株细胞的周期分布、A375 的 BrdU 掺入与 32 例组织的免疫组化相关，没有软琼脂克隆形成。讨论却写 "A MAGE-C2 inhibitor may be useful in cancer therapies for MAGE-C2-expressing tumors"。从"过表达使细胞长得快"到"抑制剂可用于治疗"，缺的是体内成瘤与给药的整段证据。

### 无法核实（需补充材料）

每张免疫共沉淀与 pull-down 面板的独立重复次数；Fig. 3 泛素化印迹的灰度定量与统计；CHX 实验的取样时点与半衰期拟合值；siRNA 与 shRNA 的敲低效率定量；B16 与 A375 的同步效率与活率；32 例组织芯片的样本编号与被排除 8 例的基线；统计软件与版本——正文与所据文本均未提供，本批判无法核实。

DeepSeek
