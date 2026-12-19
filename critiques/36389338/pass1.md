# LncRNA KCNQ1OT1 通过 miR-491-5p/TPX2-RNF2 轴增强肺鳞癌细胞放疗抵抗（*Journal of Thoracic Disease*，2022）
证据基础：全文（*Journal of Thoracic Disease*，2022；DOI: 10.21037/jtd-22-1261，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 四株细胞配了七个接种密度

`Clonogenic assay` 写"The 4 kinds of cell lines were inoculated in 6-well plates with 200, 200, 400, 800, 1,600, 2,000, and 4,000 cells per well, respectively"。四株细胞（SK-MES-1、SK-MES-1R、NCI-H226、NCI-H226R）对应七个数字，多出的三个无法归属。集落实验的结论完全依赖接种密度与照射剂量的配对：同一剂量下接种数不同，存活分数就不可比。作者既未说明每个密度对应哪一株、哪一剂量，也未报告铺板效率，而存活分数是以铺板效率归一化后算出的。这一段是全篇最基础的方法描述，却无法按字面执行。

### 抗辐射细胞系的建立过程无法复现

`X-ray irradiation` 一节写细胞"exposed to 0, 2, 4, 6, 8, and 10 Gy 6 Mv X-rays at room temperature with a radiation distance of 100 cm and a radiation area of 10 cm × 10 cm for 4 h. After cell passage, the procedure was repeated… After 8 passages, cells were used"。这里有三个无法回答的问题：一是"for 4 h"指照射持续时间还是照射后孵育时间，若是前者，10 Gy 分 4 小时给完与急性照射的生物学效应完全不同；二是每个传代周期接受的是全部六个剂量还是其中一个剂量，若全部，累计剂量将远超常规筛选方案；三是筛选终点如何判定"resistant"，文中没有给出任何中途的存活分数或 IC50 变化。以这样的描述，其他实验室无法重建 SK-MES-1R 与 NCI-H226R 这两株核心材料。

### 所有比较只用 Student t 检验

`Statistical analysis` 写"The statistical significance was confirmed using SPSS software 21.0… with Student's t-test. P<0.05 indicated a significant difference."但全文的比较结构远不止两组：集落存活曲线是六个剂量点（0 至 10 Gy）与四株细胞的组合；MTT 是五个时间点（0、12、24、48、72 h）；克隆形成与 EdU 是"对照＋si#1＋si#2"三组；挽救实验是"对照＋si＋anti-miR＋双转"四组。对这些设计逐一使用两两 t 检验而不做方差分析与多重比较校正，I 类错误会随比较次数累积。图注中大量"*, P<0.05"的星号没有标注比较的对象，读者无法知道每颗星是哪两组之间、用什么检验得出的。

### 用 MTT 的"存活率"代替集落存活分数论证放疗抵抗

`Silencing of lncRNA KCNQ1OT1 suppressed radioresistance…` 一节写"The results showed that silencing of lncRNA KCNQ1OT1 significantly repressed cell growth… and X-ray irradiation could also lead to a decrease in the survival rate"，所依据的是 Figure 3A、3B 的 MTT 结果；图注也写"(A,B)…the cell survival rate was evaluated by applying the MTT assay"。MTT 测的是活细胞代谢活性，受增殖速度与接种密度影响，不能等同于克隆源性存活。真正的放疗抵抗判据应是集落存活曲线（SF2、D0），而本文在敲低与挽救实验里都没有重做集落存活曲线：敲低组只有增殖类实验（MTT、克隆形成、EdU），挽救组（Figure 6A）也只有克隆形成与 Western blot。于是"attenuated radioresistance"这一核心结论，只有一个替代终点支撑。

### 挽救实验缺了最关键的一条曲线

`Knockdown of lncRNA KCNQ1OT1 markedly prevented…` 一节报告的双转挽救只有两项读出：克隆形成（Figure 6A）与 TPX2/RNF2 的 Western blot（Figure 6B）。若要证明"KCNQ1OT1 通过 miR-491-5p 影响放疗抵抗"，挽救实验至少还应包括：双转后照射的集落存活曲线是否回到对照水平、以及照射后凋亡率是否被 anti-miR-491-5p 逆转。这两项都没有做。目前的挽救只证明了"KCNQ1OT1 经 miR-491-5p 调控 TPX2/RNF2 的表达与增殖"，没有证明"经 miR-491-5p 调控放疗抵抗"。摘要却写"The rescue experiment results also demonstrated that miR-491-5p was involved in the inhibition of cell proliferation and the downregulation of TPX2 and RNF2 expression"，把范围限定在增殖与表达，结论段又回到"radioresistance"，两处口径不一致。

### 剂量与时间两个维度的数据结构被压成两组比较

全文的实验设计包含两个明显的重复测量维度：照射剂量（0、2、4、6、8、10 Gy，六水平）与观察时间（MTT 的 0、12、24、48、72 h，五水平）。这样的数据结构本应采用双因素方差分析或重复测量模型，考察剂量与处理之间是否存在交互作用，即"敲低是否改变了存活曲线的形状"而非仅仅"某一剂量点上是否更低"。作者的做法是逐点比较，且没有一处报告交互项。后果是：即便敲低组在每个剂量点都略低，也只能说明细胞整体增殖能力下降，不能说明放射敏感性提高——两者在放射生物学上是不同概念。集落存活曲线之所以是金标准，正是因为它通过曲线参数（SF2、D0、N 与准阈剂量）把"增殖快慢"与"修复能力"分开；本文跳过了这一步。

### 转染效率与剂量选择缺少依据

`Cell transfection` 只写"transfected with above recombinants at a concentration of 40 nM using Lipofectamine 3000"，没有给出转染后 24 或 48 小时的验证时点，也没有说明为何选择 40 nM 这一浓度；敲低效率在 Figure 2A 中给出，但 mimics 与 anti-miR 的过表达或抑制效率全文未见。若 miR-491-5p mimics 的转染效率未被验证，"miR-491-5p 过表达后 TPX2/RNF2 下降"这一因果推断就缺了第一环。同样，4 Gy 这一照射剂量在流式凋亡实验中凭空出现——集落实验用 0 至 10 Gy，MTT 用 0 至 10 Gy，凋亡实验却只用 4 Gy，没有说明该剂量是依据 IC50、临床分割剂量还是文献惯例选定的。

### 无法核实（需补充材料）

四株细胞与七个接种密度的对应关系；抗辐射细胞系的筛选方案（每轮剂量、累计剂量、判定标准）；siRNA 与 miR-491-5p mimics/anti-miR 的序列；集落存活曲线的 SF2、D0 拟合值与模型；每组重复次数与独立实验次数在图中的体现；双转挽救后照射的集落存活与凋亡数据；miR-491-5p 与 KCNQ1OT1、TPX2、RNF2 结合位点的具体序列；细胞系鉴定与支原体检测——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
