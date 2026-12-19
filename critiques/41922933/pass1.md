# 升高的激肽释放酶结合蛋白通过拮抗 AdipoR1 介导的 AMPK 信号诱导肌内脂肪沉积与运动不耐受（*Journal of Cachexia, Sarcopenia and Muscle*，2026）
证据基础：全文（*Journal of Cachexia, Sarcopenia and Muscle*，2026；DOI: 10.1002/jcsm.70261，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两种药物的剂量在方法与结果之间被互换，给药时长也对不上

「Animals」一节写的是：「Mice in the AdipoRon and fenofibrate treatment groups were given doses of 30 and 50 mg/kg/d, respectively」，并以「After 2 weeks of continuous administration, exercise endurance was assessed」收尾。而结果节「AdipoRon and Fenofibrate Improve KAL-Induced Impaired Exercise Capacity and Myosteatosis」写的是：「Six-month-old KAL-TG mice were gavaged with AdipoRon (50 mg/kg/d) or fenofibrate (30 mg/kg/d) for 4 weeks」。

两处不仅剂量互换（AdipoRon 30 对 50，fenofibrate 50 对 30），给药时长也从 2 周变成 4 周。这不是排版层面的小错：这两种药物的有效剂量区间不同，AdipoRon 常用 50 mg/kg/d、fenofibrate 常用 30 mg/kg/d，结果节的数字更接近常规；若方法节是笔误，说明稿件未核对；若实际执行的是方法节，则结果节的描述与实验不符。无论哪种，读者都无法据此重复实验，而这两组实验正是全文「治疗转化」部分的唯一体内证据。

### 转基因小鼠用 β- actin 启动子全身表达人 KAL，无法区分循环 KAL 与肌肉局部产生的 KAL

「Animals」一节交代：「this transgenic mouse line expressing human KAL ubiquitously was generated using the β-actin promoter」。β-actin 是管家启动子，全身各组织（包括骨骼肌本身）都会表达外源基因。

而全文的核心命题是「circulating KAL」作用于「sarcolemmal AdipoR1」。在一个肌肉自身就过量表达人 KAL 的模型里，观察到的 AMPK 抑制与脂质沉积既可能来自血液循环中的 KAL，也可能来自肌纤维内自分泌/旁分泌的 KAL，甚至可能来自胞内未分泌的蛋白。要区分这两条路径，需要：用肌肉特异性启动子过表达作为对照、或在 KAL-TG 小鼠上做肌肉特异性回补/敲低、或直接测定肌肉组织间隙的 KAL 浓度。三者都没有。这个设计缺陷直接影响到「KAL 是循环激素样分子」这一立论。

### 用「没有显著差异」来排除混杂，而样本量只有 4

「KAL Promotes Myosteatosis and Impairs Muscle Exercise Capacity」一节写：「no significant changes were observed in the circulating lipid levels of KAL-TG mice, thereby excluding the potential confounding effect of dyslipidemia on muscle lipid accumulation (Figure S2e–h)」。类似的还有「there was no significant difference in food intake (Figure S4c), which rules out the influence of dietary differences」。

两处都把「未检出差异」当成「差异不存在」。血清脂质与进食量都是在 n = 4 的小样本上测的（间接测热的图注为「n = 4」），这种规模下即便存在中等程度的差异也检不出来。正确的表述是「未观察到统计学显著差异，不能排除」，并给出效应量与置信区间；若要真正排除，需要预设等效边界并做等价性检验。这个逻辑问题在本文格外重要，因为「KAL 的作用独立于全身血脂」正是作者用来强调肌肉局部机制的关键论据。

### 大量终点只用 n = 3 到 6，统计节没有说明哪个比较用哪种检验

「Statistical Analysis」一节列出四种方法：「one‐way analysis of variance (ANOVA) with Tukey's post hoc test, repeated‐measures ANOVA with Dunnett's post hoc test, Kruskal–Wallis with Dunn's post hoc test or Student's t‐test, as indicated」。全文没有一处说明哪一个图用了哪一种。

更值得注意的是样本量。Fig. 3b、3d、3f、4c、4f、5a、6c、6e、6f 的图注都写「Each point represents an individual experiment (n = 3)」，也就是三次独立实验；而 Fig. 1e 的 13 月龄组只有 n = 3，Fig. 4a 的代谢参数 n = 4，Fig. 7b 的治疗实验 n = 5。全文涉及十余个终点（TG 含量、ATP、mtDNA 拷贝数、VO₂max、VCO₂、能量消耗、多个蛋白的磷酸化比值），没有任何多重比较校正。在这种规模下，若以 0.05 为阈值做数十次比较，仅偶然显著的结果就会有数个。

### 结合证据停在共沉淀与分子对接，没有直接亲和力测量

摘要写「KAL bound to sarcolemmal adiponectin receptor 1 (AdipoR1)」。支撑这一句的是一组共定位（「Pearson's correlation coefficient and overlap coefficient were used to analyse the KAL‐AdipoR1 colocalization」）、一组共免疫沉淀（「Co‐immunoprecipitation of KAL and AdipoR1 from gastrocnemius」）、以及在 293T 细胞中的重复，再加「H‐dock and PPA tools were used for protein‐binding prediction」。

共沉淀证明的是「在同一复合物中可被一起拉下来」，不能排除由第三个蛋白桥接；共定位在光学分辨率下只能说明同一区域。真要主张「结合」，需要纯化蛋白之间的直接结合实验（表面等离子共振、等温滴定量热、或固定化配体的结合测定）以及竞争实验（例如过量 AdipoR1 胞外域能否阻断 KAL 对 AMPK 的抑制）。文中没有做，而分子对接的分数只是计算预测，不能替代实测。

### 动物实验只有雄性，且没有随机化、盲法与样本量依据

「Animals」一节写「All experimental animals were male」。这在代谢与肌肉研究中会限制结论的外推——雌雄小鼠在脂质代谢、线粒体功能与运动能力上都有差异，而本文的核心表型正是这三项。

同一节还交代了「a heterozygous intercross strategy was employed to generate experimental mice/rats with defined genetic backgrounds and littermate controls」，这一点做得规范；但没有任何一句说明分组是否随机、行为学与组织学评估是否盲法、样本量如何确定。治疗实验写「randomly divided into four groups」，其余实验未提。

### 无法核实（需补充材料）

AdipoRon 与 fenofibrate 的实际给药剂量与时长；KAL-TG 小鼠各组织的表达谱与肌肉局部 KAL 浓度；血清脂质与进食量差异的效应量与置信区间；每种统计方法对应的具体图；样本量估算依据；随机化与盲法安排；共沉淀中是否检测了桥接蛋白；纯化蛋白的结合亲和力；雌性小鼠的数据。以上信息在正文与可见补充材料中均未给出，本批判无法核实。
DeepSeek
