# LINC00673-v4 通过激活 WNT/β-catenin 信号促进肺腺癌侵袭（*Proceedings of the National Academy of Sciences of the United States of America*，2019）
证据基础：全文（*Proceedings of the National Academy of Sciences of the United States of America*，2019；DOI: 10.1073/pnas.1900997116，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 生存分析的高/低表达切点是从结局反推出来的

结果一节写「the cutoff value for distinguishing high versus low expression was selected using receiver operating characteristic [ROC] curve analysis」，对 TANRIC 数据则写「determination of the cutoff value for predicting survival was performed using X-tile bioinformatics software」。两种方法有一个共同点：切点都是为了让"高/低两组之间的生存差异最大"而搜索出来的。X-tile 的做法是穷举切点、取 log-rank 统计量最大者，ROC 切点若以生存状态为分类标签，本质上也是同一件事。这会系统性地放大生存差异：即使表达量与生存无关，把 119 例反复切分也几乎总能找到一个"显著"的切点。正确的做法是预设切点（中位数、四分位或已发表的阈值），或在训练集中确定后锁定、在独立验证集中使用。本文的 Figure 1F 与 Figure S3F 都用这种方式分组，随后又用 Cox 模型报告预后价值，切点优化的乐观偏倚没有被任何一句话提及，也没有做切点敏感性分析（例如换用中位数后 P 值如何变化）。

### 在体实验的动物数从头到尾没有出现

Figure 3 的图注描述了尾静脉注射、心内注射与 GapmeR 治疗三组实验，但没有任何一处给出每组小鼠的只数；Figure 3G 只写「The number of mice in which the metastatic lesions were detected is summarized」，把结果表达为"检出转移灶的小鼠数"，同样没有分母。方法一节也没有说明每组 n。生物发光信号强度是连续变量，可以做统计；但"检出转移灶的小鼠数"是计数或比例，必须有分母才能判断差异是否可靠。在一项同时使用三种接种途径（尾静脉、心内、皮下）的研究里，动物数的缺失使读者无法评估每组是否有足够的把握度，也无法判断实验是否做过重复。这与本文其余部分相对完整的报告形成反差：细胞实验一律标注"three independent experiments"，动物实验却连每组几只都不给。

### GapmeR 治疗实验缺剂量、给药方案与靶点敲低验证

结果写「we also utilized an antisense LNA GampeRs for LINC00673-v4 to treat LAD metastatic models by directly i.v. injecting it into the lateral tail vein of the nude mice. The LINC00673-v4 antisense LNA GapmeRs-treated groups showed a significant reduction of metastatic burden compared with the antisense LNA GapmeRs negative control-treated group」。这一段没有给出：GapmeR 的序列与化学修饰、剂量（mg/kg）、给药频次与疗程、给药起始时间（接种前、接种同时还是成瘤后）、载体或溶剂、以及最关键的——肿瘤或转移灶内 LINC00673-v4 是否被实际敲低。最后一点尤其要紧：若没有在取材后测 v4 的表达，就无法排除"转移负荷下降"来自 GapmeR 的非特异毒性（LNA GapmeR 在体内可引发免疫刺激与肝毒性）而非靶点抑制。文中也没有体重曲线、肝酶或死亡率数据。作为全文唯一的治疗性实验，这一段的报告密度明显低于其余部分。

### 统计方法与数据结构的匹配问题

「Statistical Analysis」写「For pairwise multiple comparisons, one-way ANOVA followed by Dunnett's multiple comparison test was used」。Dunnett 检验的适用场景是"多个处理组与同一个对照组比较"，而"pairwise multiple comparisons"通常指所有两两组合（对应 Tukey 或 Bonferroni）。正文与图注中两种用法都能找到：Figure 1C 是多个细胞系对一株正常细胞（适合 Dunnett），Figure 2E 与 2F 则是多个敲低组与对照比较（也适合 Dunnett），但 Figure 4D 涉及"过表达/对照 × 敲低 TCF4/LEF1"的多格设计，用单因素方差分析加 Dunnett 无法处理交互。此外，Figure 1F 的生存曲线用 log-rank，正文没有报告风险比与 95% CI；Table S11 的相关分析用 Spearman，正文只给 r 与 P，没有说明是否校正了年龄、性别、分期与吸烟。这些都不影响单个 P 值的计算，但影响"多组比较"与"多变量"两层结论的可靠性。

### 临床相关性那一组用的是泛 LINC00673，而不是 v4

Figure 7A 用作者自采标本测 v4 与五个下游指标的 Spearman 相关（r=0.191–0.238）；紧接着 Figure 7B 换成 TANRIC 数据库 488 例肺腺癌，而图注写「The association of LINC00673 and Twist, HOXB9, MMP9, as well as VEGF in 488 cases of LAD specimens was analyzed using TANRIC datasets」——用的是"LINC00673"这一基因层面的整体表达，不是 v4。作者自己在结果开头就承认「data in the TANRIC dataset and ISH assay do not distinguish LINC00673 isoforms」，那么把 488 例中"LINC00673 与 Twist/HOXB9/MMP9/VEGF 正相关"当作"v4 临床上也促进通路激活"的证据，就把异构体层面的结论架在了基因层面的数据上。这两组数据在文章里被并列陈述（「Additionally, we analyzed the data of the LAD patient cohort collected in the TANRIC database … suggesting that in LAD patients, LINC00673-v4 clinically contributes to activation of the WNT/β-catenin signaling pathway」），读者很难察觉其中一组并没有测到 v4。若 v3（第二丰度的转录本，已有文献报道其促癌作用）在 TANRIC 的探针中占主导，这一相关完全可能由 v3 驱动。

### 无法核实（需补充材料）

生存分析切点的敏感性分析（换用中位数后各组例数与 P 值）；Cox 模型是否纳入分期、年龄、性别与治疗；每组小鼠的确切只数与实验重复次数；GapmeR 的序列、剂量、频次、起始时间与体内敲低效率；GapmeR 的毒性监测（体重、肝酶、死亡率）；Figure 3G 中各转移部位的分母；SI Appendix 图 S1–S13 与表 S1–S11 的内容；119 例队列的随访时长与治疗背景。以上正文与图注均未提供，本批判无法核实。

DeepSeek
