# iNOS 对维持大鼠抗日本血吸虫感染的 Th1/Th2 应答与细胞因子/趋化因子产生是必需的（*PLoS Neglected Tropical Diseases*，2022）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2022；DOI: 10.1371/journal.pntd.0010403，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **核心命题需要小鼠臂，本文一只小鼠也没有感染；而 NO 本身从未被测（第一遍与第二遍共同发现，最要害）**：实验只有 WT 与 iNOS-KO 两组大鼠。摘要写"Unlike iNOS-KO mice, Th1-associated cytokines were also decreased in the absence of iNOS in rats"，作者总结写"the difference in iNOS levels between mice and rats is responsible for the different immune responses"，但小鼠数据全部来自引文；方法一节的 `Scanning electron microscopy` 甚至出现"Parasites collected from infected mice"，说明正文里残留着不存在的小鼠实验。同时，全文没有 Griess 法、没有亚硝酸盐、没有 iNOS 蛋白或精氨酸酶活性——标题里的 NO 是借前作承接的，本文实测的只有基因型。

2. **每组 5 只、4 只、9 只交替出现，"repeated twice"与 n 混写；两因素结构被拆成逐点 t 检验（第一遍发现，最要害）**：Fig 1A/1D 为 5 只/组，Fig 1E 生存为 9 只/组，Fig 4G–H 为 4–5 只/组，Fig 6 为 4 只/组，Fig 2/3/5 的图注写"repeated twice with similar results, n = 5"。方法只有一句"student's unpaired T-test with Welch's correction or one-way ANOVA or the F-test"，读者不知道哪张图用哪一个；"基因型 × 时间"（0、1、4、7、12 周）的两因素设计被拆成逐时间点的两组比较，既检验不了交互，也让四十余次细胞因子比较的多重性完全失控。蠕虫负荷以"Percentage worm load"表示，分母从未定义，"1.5-fold at week 1"与"3-fold at week 7"因此无法换算成绝对虫数。

3. **肺纤维化的方向被摘要写成单向，肝纤维化的归因用了一个未测量的变量（第二遍发现，重要）**：第 7 天 KO 组胶原比 WT 多"an average of 78% increase"（P<0.01），第 14 天 KO 组比 WT 少"a slight, non-significant, reduction (27%)"（P>0.05）。真正显著的那一半指向"NO 抑制纤维化"，摘要却只保留"high levels of NO in rats can promote the development of pulmonary fibrosis"。肝纤维化被归因于"the marked increased egg production and the viability of parasite eggs"，而全文没有任何虫卵计数、没有每克肝组织虫卵数、没有毛蚴孵化率。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写："该研究用 TALENs 制备的 iNOS 全身敲除 SD 大鼠，报告 iNOS 缺失后日本血吸虫灌注回收虫数在感染 1 周与 7 周升高、1000 条尾蚴感染后 9 只全部于第 11–34 天死亡、脾与肝内 CD3+ T 细胞比例下降而 CD19+ B 细胞升高、血清与肝内 Th1/Th2 细胞因子及多种趋化因子降低；作者并报告过继转移 WT 腹腔巨噬细胞可部分恢复脾细胞产生 IFN-γ 与 IL-4 的能力。上述结果均为大鼠单一物种内的观察，NO 水平与小鼠对照未在本文测定。"

理由：把 iNOS 敲除大鼠做出来并跑完这一整套表型，是一项有分量的工作。全身敲除大鼠在当时并不常见，作者用它同时拿下了蠕虫负荷、生存、脾/淋巴结/肝三部位流式、血清 14 重细胞因子、肝内 qPCR 与免疫组化、过继转移救援、以及虫卵诱导的肺肉芽肿模型，八条独立读数方向基本一致：iNOS 缺失的大鼠既不能有效排虫，也不能维持正常的 Th1/Th2 分泌能力。Fig 1E 的生存表型（1000 条尾蚴下 KO 组 100% 死亡、WT 组零死亡）是整篇最硬的证据，Fig 4E/4F 用 SWA 体外再刺激把"血清低"与"细胞分泌能力低"区分开来，Fig 5 把血清与肝内两个隔室并列，这些都是有设计感的安排。压住评级的不是工作量，而是三处结构性缺口：核心命题缺一个物种、关键中介量缺一次实测、以及纤维化的方向在摘要里被修剪成单向。

还需要说明这份评级的边界。本文的数据在"大鼠 iNOS 缺失会削弱抗血吸虫免疫"这一层上是自洽且可重复的，且作者在结论里主动写了系统性敲除的局限（"we cannot determine which iNOS-expressing tissues or cell subsets are the primary drivers"），这种自陈在同类文章里并不常见，值得肯定。但自陈局限不能替代补对照：naïve KO 大鼠的血清 TNF-α、IL-1β、IL-6 与 IFN-γ 已经显著高于 naïve WT（Fig 3A、3B），LN 中 CD4+ T 细胞也偏低（Fig 2C、2D），这个基线偏移意味着感染后的所有差异都可能是"从一个不同的起点出发"，而不是"NO 调控抗虫免疫"。全文没有对这一基线做任何校正，也没有用骨髓嵌合或条件性敲除把免疫细胞来源的 iNOS 分离出来。因此本文适合被引作"iNOS 缺失大鼠的表型描述"，不适合被引作"NO 是大鼠与小鼠抗性差异的原因"。

**无法核实清单**

- iNOS 敲除的基因型鉴定，以及 iNOS 蛋白/NO 缺失的直接验证；
- 血清亚硝酸盐、硝酸盐与精氨酸酶活性（全文无）；
- 每张图每组的确切动物数，及"repeated twice"是 5 只还是 10 只；
- 蠕虫负荷百分比的分母（回收率还是相对 WT 的归一化值）；
- 生存曲线的检验方法与中位生存时间（无 log-rank P 值）；
- 肺肉芽肿大小的实测值（以"we have described previously"代替）；
- 组织学 IOD 定量的判读者、盲法与视野选择规则；
- 虫卵产量与虫卵活力的计数（被用来解释肝纤维化但未测量）；
- 过继转移后受者 NO 水平与供体细胞分布；
- 数据可得性声明与资助信息（抽取文本中未见）。

**最关键的三条修改建议**

1. **补上小鼠臂或改写核心命题**：若要保留"大鼠与小鼠差异由 iNOS 决定"这一结论，必须在同一实验室、同一虫株、同一时间点加入 WT 小鼠与 iNOS-KO 小鼠的平行组；若不能补，摘要与讨论应改为"在大鼠中，iNOS 缺失削弱抗血吸虫 Th1/Th2 应答"，并把小鼠部分明确标为文献推断。同时补测血清亚硝酸盐/硝酸盐与精氨酸酶活性，让"NO"成为实测变量。
2. **统一统计模型与分母**：用两因素方差分析（基因型 × 时间）或混合效应模型替代逐点 t 检验，报告交互项与多重比较校正；在方法中逐图写明使用哪种检验；把蠕虫负荷改为绝对回收虫数并注明回收率；为生存曲线补 log-rank 检验与中位生存时间；明确每组动物数与"repeated twice"的含义。
3. **修正纤维化的表述并补齐归因证据**：摘要与结论应写成"iNOS 在虫卵诱导肺肉芽肿的急性期（第 7 天）抑制胶原沉积，在慢性期（第 14 天）该差异不再显著"，不得只保留"promote"；若要保留"虫卵产量增加导致肝纤维化加重"的解释，必须补每对虫产卵量、每克肝组织虫卵数与毛蚴孵化率；同时更正伦理批号（2012CB53000 为 973 项目编号）、补兔的伦理覆盖、补写数据可得性段落。

DeepSeek
