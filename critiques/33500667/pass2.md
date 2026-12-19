# SERPINA4 rs2070777 AA 基因型与中国南方人群复发性流产风险升高相关（*International Journal of Women's Health*，2021）
证据基础：全文（*International Journal of Women's Health*，2021；DOI: 10.2147/ijwh.s290009，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 正文把 OR 的方向读反了，两张表对"风险基因型"的定义也相反

结果段写：「Compared with the rs2070777 AA genotype, the AT/TT genotypes were associated with a higher risk for women with two to three miscarriages (adjusted OR=1.548, 95% CI=1.088–2.201, P=0.0151) due to the cumulative effect of gene mutations」。这句话字面意思是：以 AA 为参照，AT/TT 风险更高。这恰好与全文的核心结论相反——摘要、标题与讨论都主张 AA 是风险基因型（AA vs AT/TT adjusted OR=1.409）。同一段还给出一个牵强的解释（"微效基因累积"），把一个方向错误包装成机制发现。更根本的问题是两张表对"风险基因型"的定义互相矛盾：Table 2 的注释写「The risk genotypes used for the calculation were rs910352 CT/TT + rs2070777 AA」，而 Table 3 的注释写「The combination of risk genotypes used for the calculation was SERPINA4 rs910352 CT/TT + rs2070777 TT」。同一个位点，一张表把 AA 当归险、另一张表把 TT 当归险。这意味着 Table 3 的"合并"列不是在 Table 2 的合并分析上分层，而是用了一套方向相反的编码。在这种定义下，表 3 中"35–40 岁合并 OR=1.571"这一被摘要点名的结果，其参照组与暴露组的含义需要重新推倒。

### 对照人群是"至少两次正常妊娠"的超正常选择

对照的纳入标准是「The control women had undergone at least two normal pregnancies and had no history of miscarriage」，且与病例一样来自「Guangzhou Women and Children's Medical Center (Department of Gynecology)」2017 年 6 月至 2019 年 6 月的常规抽血。以"已生育两次以上且从未流产"作为对照，等于把生育力最强的女性挑出来做参照，这一类对照在流行病学上被称为超正常对照（supernormal controls），它会使暴露（风险基因型）在对照组中的频率被系统性压低，从而放大 OR；如果该基因型同时影响生育力而非仅仅影响流产，这种放大尤为明显。与此并列的还有取样途径带来的选择偏倚：对照组是在妇科门诊做常规血液检查的女性，病例来自同一科室的复发性流产门诊，两者在就诊原因、年龄构成与合并症上都可能不同，而作者只校正了年龄。真正能缓解这一点的信息——连续纳入的筛查总数、拒绝参与者的人数与原因、病例与对照的时间匹配——一项都没有。

### 摘要与标题只保留了较弱的那个位点

Table 2 中 rs910352 的信号明显强于 rs2070777：CT vs CC 的 adjusted OR=1.579（95% CI 1.252–1.992，P=0.0001），TT vs CC 的 adjusted OR=1.524（1.134–2.049，P=0.0052）；而 rs2070777 的 AA 隐性模型是 OR=1.409（1.032–1.924，P=0.0309）。标题与摘要的结论句却只提 rs2070777：「Our study suggests that SERPINA4 rs2070777AA genotypes might contribute to an increased risk of recurrent miscarriage」。摘要的 Results 里虽然列出了 rs910352 的两个 OR，但在结论句里消失了。这种选择没有给出理由，而两个位点相距仅若干千碱基、几乎必然存在连锁不平衡——作者既没有报告 r² 与 D′，也没有做单倍型分析。若两者高度连锁，则"两个独立位点各自关联"是同一个信号被数了两遍；若两者不连锁，则更强的那个信号被从结论里删掉就更需要解释。缺 LD 结构，读者无法判断本文报告的到底是两个发现还是一个。

### 关联到"发病机制中的作用"之间没有桥

讨论写「We propose that the rs28270177 AA variant might play an important role in the pathogenesis of patients with recurrent miscarriage」，引言也把 SERPINA4 定位为"通过炎症参与多种疾病"。但从"内含子位点与流产史在统计上相关"到"参与发病机制"，中间需要至少一层生物学证据，而本文一层也没有：没有测 kallistatin 的血清或蜕膜表达，没有 eQTL 或等位基因特异表达分析，没有在滋养细胞或蜕膜细胞里做位点的功能实验，也没有动物模型。全部证据就是一个 2×2 表的 OR。这类候选基因关联研究在过去二十年里被大量重复失败，常见原因正是本文缺失的这几项：样本量不足、人群分层、多重检验、以及缺乏功能验证。作者在局限性里列了三条（位点覆盖少、样本量小、未采集饮食与环境暴露），却没有把"没有功能证据"列为局限——这恰恰是最需要写明的一条。

### 35–40 岁亚组的结果不能承担它在摘要中的分量

摘要把「having one to two unfavorable genotypes is associated with an increased risk of recurrent miscarriage in women 35–40 years of age」单列一句。这个亚组的样本是病例 134 例、对照 237 例（Table 3 的合并列「134/237 119/134」），OR=1.571（1.135–2.175），P=0.0065。在六个亚组里挑出唯一显著的一个并写进摘要，是典型的亚组多重性：六个亚组乘以两个分层变量、再乘以多种基因模型，出现一个 P=0.0065 并不意外。与之对照，<35 岁合并组 OR=0.873（0.602–1.267），>40 岁 OR=1.277（0.858–1.900），三个年龄组的 OR 没有单调趋势，也不构成"年龄越大风险越高"的剂量关系。作者在讨论中引用「this risk increases to 75% in women older than 40 years」来说明年龄的重要性，却正好与本文 >40 岁组不显著的结果相反。一个有生物学意义的年龄交互应当表现为趋势，而不是中间一档凸起。

### 效应量与外推边界

把本文的 OR 换算成绝对风险，需要一个基线风险值，而本文没有提供中国南方人群同龄女性的复发性流产发生率，也没有提供对照组中风险基因型的频率可用于计算人群归因分数。在 OR≈1.4、基因型频率约 11%–15% 的情形下，即使关联为真，其人群归因份额也很有限。摘要却把它写成「might contribute to an increased risk」，讨论更进一步说「might play an important role in the pathogenesis」。对临床读者而言，更重要的判断是：这个位点是否能在已有临床变量（年龄、抗磷脂抗体、既往流产次数、胚胎染色体）之上提供增量信息。本文没有做任何受试者工作特征曲线或净重分类改善的分析，也没有把基因型与临床变量放进同一个模型比较，因此"是否有临床用处"这一问题在本文中没有被提出，遑论回答。

### 无法核实（需补充材料）

两位点之间的连锁不平衡（r²、D′）与单倍型分析；血清或蜕膜 kallistatin 水平；eQTL 或等位基因特异表达；两组既往妊娠总数、活产数与末次妊娠时间；连续纳入的筛查人数、拒绝参与人数与时间匹配方式；中国南方人群同龄女性的基线复发性流产率；基因型与临床变量的联合模型（ROC、NRI）；亚组分析是否预先设定；Table 3 中风险基因型定义的依据。以上正文与表格均未提供，本批判无法核实。

DeepSeek
