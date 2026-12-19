# 以移植人胃类器官模拟体内诱导胃源性产胰岛素细胞（*Stem Cell Reports*，2025）
证据基础：全文（*Stem Cell Reports*，2025；DOI: 10.1016/j.stemcr.2025.102708）

## 第一遍：研究方法与统计

### 一个细胞系、两个克隆，独立来源只有一份

所有体内外实验都来自 HUES8 这一株 hESC。Methods 提到 HUES8 与 HUES9 都做过打靶，但结果部分"two NPM-hESC clones"来自哪一株、是否为同一株的两个克隆，文中没有明说；图注里的 n = 4 是四个类器官批次还是两次分化各两批，也没有交代。作者在讨论中把"only a single hESC line (HUES8)"列为局限，这是诚实的，但写作与数据的对应仍应更清楚：如果两个克隆同源于一株，那么"可重复"只证明了克隆间差异可控，没有证明供者间差异可控。

### GSIS 用配对单尾检验，理由未给

统计节写 "For glucose-stimulated insulin secretion experiments, paired one-tailed t tests were used to compare low glucose versus high glucose"。低糖对高糖的方向在生理上确实只有一种可能，用单尾有其道理，但文中没有说明为何不采用更保守的双尾，也没有给出每个条件下所用的类器官个数与每份样本的复孔数。对一个效应大小未知的新体系，单尾检验会把 P 值压低约一半；若 GSIS 的刺激倍数本身只有两倍左右，这个选择就足以决定"显著"与"不显著"。

### 血糖曲线的多时点比较与图注自相矛盾

Fig. 5B 图注写 "two-way ANOVA with Dunnett's test"，这本身合适；但图注的结论句是 "showed rapid reversal of hyperglycemia ... which was maintained until the end of the experiment"，而结果段写 "statistically significant difference ... can only be established for the first 2 weeks"。两处对同一曲线的判断相反。图注随后又出现单位错误："stabilizing at 200–300 mg/kg blood glucose"，血糖单位应为 mg/dL。血糖是本文的核心功能终点，图注的结论句与单位都必须与正文一致。

### Dox 给药时长在三个位置给了三个数

Fig. 5A 流程示意写 Dox 溶于饮水给药 2 周；结果段写 "administered Dox in their drinking water for 5 weeks"；讨论写显著性出现在 "day 10–24" 这一"对照血糖稳定"的窗口。三种说法对应三种不同的实验时间轴，读者无法确定诱导窗口、观察窗口与取材时点各是多长。对以"诱导后功能维持"为核心主张的研究，时间轴是首要信息。

### 缺"移植但未诱导"的阴性对照

实验分组是 NPM-hGO 移植后给 Dox 与不给 Dox。缺的是第三组：移植未携带 NPM 构建的 hGO（或空载体 hGO）并同样给 Dox。缺这一组，就无法区分血糖改善来自 NPM 诱导的 GINS 细胞，还是来自移植手术本身、类器官分泌的其他因子、或 Dox 对宿主的非特异效应。作者已经设了 −Dox 对照，说明知道要控制诱导这一变量；但没有控制"移植"这一变量。

### 没有测小鼠胰岛素或 C 肽

STZ 三剂 50 mg/kg 后，对照组的血糖自发回落（作者在结果与讨论中都写出），这提示残余的小鼠 β 细胞在恢复。要证明血糖改善由人源 GINS 细胞承担，除测人胰岛素外，还应测小鼠胰岛素或小鼠 C 肽，证明宿主自身胰岛素分泌没有同步回升；或用更强的 STZ 方案把内源 β 细胞清空。文中只测了人胰岛素（"detected in Dox-treated animals but not in controls"），没有给出检测下限与判定阈值，"未检出"的说服力因此有限。

### 组织学计数的独立单位未定义

Fig. 4J、4P 的图注写 "Over 500 insulin+ cells counted from at least 10 independent sections"。10 张切片来自几只小鼠？若来自 3–4 只，切片数是伪重复；若一鼠一张，则 10 张对应 10 只鼠，与 n = 6 的移植组数不符。以细胞比例为读数的免疫组化定量，必须先说明"每鼠取几张、是否先按鼠平均"，否则百分比的标准误会被低估。

### scRNA-seq 的样本结构与 QC 未在正文交代

8,363 个 mCherry⁺EPCAM⁺ 细胞来自几次实验、几个类器官，正文未写；β 样细胞占 51.0%、胃祖细胞占 39.8% 这些比例以细胞为分母，若来自单个类器官，比例的可重复性未知。双细胞去除、线粒体基因比例阈值与批次整合方法也未在正文出现。这些不影响"存在 β 样细胞群"的定性结论，但影响"半数细胞已转化"这一量化陈述。

DeepSeek
