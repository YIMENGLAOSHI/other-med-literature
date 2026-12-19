# NFATc3 通过正向调控 RIG-I 介导的干扰素转录抑制肝癌发生与 HBV 复制（*OncoImmunology*，2020）
证据基础：全文（*OncoImmunology*，2020；DOI: 10.1080/2162402x.2020.1869388）

## 第一遍：研究方法与统计

### 标本来源地与伦理批准机构不是同一个单位

Methods 写"Seventy-five pairs of frozen HCC samples were collected from the Affiliated Cancer Hospital of Zhengzhou University from 2009 to 2012"，紧接着写"The study protocol was approved by the Ethics Committee of Peking University Health Science Center"。标本在郑州采集、伦理在北京批准，两者之间没有一句关于样本共享、材料转移协议或郑州方面伦理备案的说明。对一份 2009–2012 年采集、跨越两家法人的标本库，这不是形式问题：读者无法判断供者同意的范围是否覆盖异地研究，也无法核对批号（文中未给任何伦理批号）。

### TCGA 生存分析的"最佳截断"没有任何校正

Figure 1b 用 KM plotter 的 best cutoff 把 364 例（正文写 n = 343）分成高低两组，log-rank 得 P = .048。这种先在全样本上搜索最优切点、再在同一批样本上报告 P 值的方法，会系统性低估 P 值；文中既没有做切点搜索的多重性校正，也没有多因素 Cox（年龄、分期、病因、治疗），更没有检验比例风险假设。P = .048 距离 0.05 只有 0.002 的余量，任何一个混杂因素的调整都可能把它推过线。Figure 1e 的本队列分析（n = 60，P = .021）用的是同一套"高/低表达"二分法，但 75 例中为何只有 60 例进入生存分析、15 例如何剔除，全文没有交代。

### 非配对 t 检验用在明显不配对、样本量悬殊的两组上

Figure 1a 比较 TCGA 的肿瘤（n = 372）与非肿瘤（n = 50），图注写"un-paired Student's t-test"。TCGA 的 non-tumor 是癌旁组织，多数病例本可与肿瘤配对，作者选择了非配对检验；两组样本量相差 7 倍，方差齐性几乎不可能成立，却未见 Welch 校正或非参数检验。同样的写法出现在 Figure 1c：7 例正常肝、75 例癌旁、75 例肿瘤，三组之间两两比较，未做多重校正，也未用配对检验处理"同一患者的癌与癌旁"这一天然配对结构。

### 44% 那个数字的分母与图注不一致

正文写"NFATc3 gene was deleted in 44% (152/343) HCC tissues"，而 Figure 1f 的图注写"copy number alterations … in tumor tissues (n = 372) in TCGA-HCC database"。152/343 = 44.3%，152/372 = 40.9%，两个分母对应两个不同的率。这不是四舍五入的差别：CNV 分析的可评估例数与表达分析的可评估例数本来就不同，作者应当分别说明，而不是在正文与图注里各用一个。

### 同一只裸鼠两侧接种，却按非配对样本统计

Methods 写"2.5 × 10⁶ WT and NFATc3-KO SMMC7721 cells were injected into underarm skin on each side of the same nude mouse simultaneously (6-week old, female)"，Results 又写"subcutaneously injected … into 4-week-old nude mice"——年龄一处 6 周、一处 4 周。更重要的是设计：同一宿主左右两侧分别接种 WT 与 KO，这是典型的配对（within-host）设计，统计却用"un-paired Student's t-test"（Figure 2d 图注）。同一只鼠的免疫状态、体重、笼位、批次完全共享，两侧肿瘤不独立；以瘤为观察单位做非配对检验，等于把配对设计的信息丢掉，同时高估自由度。Figure 2d 的"n = 10"是 10 只鼠还是 10 个瘤，图注也没有说清。

### RNA-seq 只有三次培养，却报出 10⁻¹⁷ 量级的校正 P

Figure 4a–d 的图注写"(a-d) n = 3 cultures"，即每组三次独立培养的 bulk RNA-seq。正文报告 IFNL1 在 KO 组下降"−Log10 (P adjust) = 17, Log2 (fold change) = 2.21"。以每组 3 个样本做负二项检验，得到 10⁻¹⁷ 的校正 P 值，反映的是测序深度带来的计数精度，而不是生物学重复间的变异；这类量级的 P 值在 n = 3 的 bulk RNA-seq 里不应被当作效应可靠性的证据。DEG 的筛选阈值只写"fold change > 2"，没有给 FDR 阈值。

### 一个基因在两张图里给了相反的结论

Figure 4c 的正文描述是："the expression of IFNL1 was significantly downregulated … However, the expression of IFNB1, IFNL2 and IFNL3 showed no significant difference between two groups"；而 Figure 4e 的 qRT-PCR 又写"mRNA levels of IFNL1, IFNB1, ISG15, ISG54 and RIG-I were significantly lower in NFATc3-KO … cells"。同一对细胞、同一种刺激（SeV），RNA-seq 说 IFNB1 无差异、qPCR 说显著下降。摘要与讨论的核心机制恰恰是"NFATc3 结合 IFNL1 与 IFNB1 两个启动子"，这条内部矛盾直接影响双靶点这一定位。

### HBV 在体实验的动物数与观察窗都不够

Figure 3d 的水动力注射实验，Methods 只给 16 µg 质粒、2 mL PBS、5 秒内尾静脉注射、第 3/5/7 天取血清，没有给每组小鼠数、没有给重复次数、没有给血清 HBV DNA 的检测下限。HDI 模型的转染效率在个体间差异极大，通常需要每组 5–8 只才能看出组间差异；三天到七天的窗口也只能反映瞬时复制，无法说明对 cccDNA 或长期病毒载量的影响。

### 一个没有定义的"otherwise"

统计一节只写"Student's t-test was used, otherwise, independent sample rank sum test was used"。"otherwise"没有定义判据（正态性检验？方差齐性？），全文也没有一处多重比较校正，而 Figure 5b/c、Figure 7a–i 都是多组多因子的设计。

DeepSeek
