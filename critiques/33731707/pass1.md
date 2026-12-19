# PEDF 通过抑制淋巴管生成阻断鼻咽癌淋巴转移（*Cell Death & Disease*，2021）
证据基础：全文（*Cell Death & Disease*，2021；DOI: 10.1038/s41419-021-03583-1）

## 第一遍：研究方法与统计

### 体外实验的生物学重复数未在任何图注中明确报告

全文所有体外实验（CCK8 增殖、EdU、凋亡、划痕、transwell、成管、ELISA 等）的图注都没有明确报告独立生物重复数（n 表示什么？技术重复还是独立细胞系重复？）。Figure 2I/J 的动物实验明确写了"n = 5"，但 Figure 3A-F 的体外实验只写了"results are presented as mean ± SD"——没有 n 值。方法学部分只写"all samples were assayed in triplicate"（针对 qPCR），但 CCK8、transwell、成管、凋亡等实验的重复数没有给出。这种信息缺失影响了对统计学功效和结果可靠性的判断：如果 CCK8 只有 3 个技术重复而没有独立生物重复，那 SD 值会偏小、p 值偏乐观。

### 动物模型样本量 n=5/group 统计功效不足

裸鼠 popliteal lymph node metastasis 模型的每组 n=5。结果显示 PBS 组 4/5 有转移、PEDF 组 0/5 有转移——这是一个 4/5 vs 0/5 的分类结果，Fisher 精确检验的单侧 p=0.048，刚好在 0.05 边界上。但 n=5 的两组比较对于连续变量（淋巴结重量、肿瘤体积）来说统计功效极低：两组如果真实差异是 2 倍标准差，post-hoc power 约 0.30，远低于常规接受的 0.80。文中只报告了 unpaired two-tailed Student's t test 的 p 值，没有报告效应量（Cohen's d）或 95% CI，也没有做 Welch's t test 的敏感性分析。

### 患者生存分析中 PEDF positive 比例极低（8.9%），分类阈值的选择缺乏依据

168 例 NPC 患者中"only 8.9% (15/168) had positive PEDF expression"（Discussion 中写）。作者将 PEDF expression 分为"positive"和"negative"两组，但没有报告：① 分类的 cutoff 值是什么（IHC 染色 score ≥ 1？≥ 2？）；② 这个 cutoff 是主观设定还是 ROC 曲线确定；③ PEDF expression 在 168 例患者中的连续分布形态——如果绝大多数患者是"negative"（153/168），两组分布极不对称，Kaplan-Meier 生存分析中 positive 组的统计功效非常低，log-rank 检验的 p 值（文中未具体给出）的可靠性存疑。

### 细胞系选择未解释

体外实验使用了 S18、5–8 F、S26、6–10B 四株 NPC 细胞系和 hLECs（人淋巴管内皮细胞）。方法学部分只写"Human NPC cell lines S18, S26, 5–8 F, 6–10B were gifted by professor Chaonan Qian"，没有解释为什么选择这四株而非其他更常用的 NPC 细胞系（如 CNE-2、CNE-1、HONE1），也没有给出这四株细胞系的基本生物学特征（来自哪个转移部位、EBV 状态、上皮-间充质转化状态）。这一缺失使得"PEDF 在 NPC 细胞中的作用"是否能推广到其他 NPC 细胞系无法判断。

### rPEDF 处理浓度的选择未报告依据

文中使用了 320、640、1280 nM 三个 rPEDF 浓度处理 hLECs，以及 640 nM 处理 NPC 细胞。方法学部分没有说明这些浓度的选择依据（是参考了 PEDF 抑制血管生成文献中的常用浓度？还是自己做了 dose-response？），也没有报告这些浓度在体外是否处于生理相关范围（体内 PEDF 浓度通常在 nM 级，取决于组织）。

### 无法核实（需补充材料）

体外实验的独立生物重复数；动物实验 n=5 两组比较的 post-hoc power 计算；PEDF positive/negative 分类的 cutoff 值和 ROC 分析；rPEDF 浓度选择的依据和 dose-response 实验数据；四株 NPC 细胞系的 EBV 状态、转移部位、EMT 状态；NF-κB inhibitor/activator 的 rescue 实验中独立重复数；Western blot 和 IHC 的定量方法（灰度分析还是流式？）和 n 值——这些决定实验结果可靠性的关键参数，正文均未充分提供，本批判无法核实。

DeepSeek
