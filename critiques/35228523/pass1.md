# 柚皮素靶向巨噬细胞 TFEB–14-3-3ε 界面抑制腹主动脉瘤（*Cell Discovery*，2022）
证据基础：全文（*Cell Discovery*，2022;8:21；DOI: 10.1038/s41421-021-00363-1）

## 第一遍：研究方法与统计

### CMap 的"预测"只有浮点下限级别的显著性

正文写 "Figure 1b lists the top ten compounds that showed the highest significance (P < 2.2e−16) and correlation (correlation coefficient: 0.236–0.323)"，柚皮素被挑出的依据是 "R = 0.24, P < 2.2e−16"。这里有三个叠加的问题。第一，2.2e−16 是双精度浮点的显示下限，十个候选共享同一个"极显著"，真正的排序量是相关系数；第二，0.236–0.323 这个区间本身很窄，R=0.24 落在下缘，与另外九个候选在强弱上没有可分辨的差别，也就是说"排名前十"并不等于"相关性最高"；第三，以多西环素为种子做全库相关属于上万次比较，文中既没有置换检验、也没有 FDR 或零分布，Methods 只写 "we then performed a correlation analysis between doxycycline and all the other drugs ... on an in-house computer program"，CMap 版本、细胞系与剂量一概未提。以这样的流程产生的候选，只能算假设生成；把它写成"通过 CMap 探索出柚皮素是候选药物"，是把筛选项当成了结论项。

### 动物数量在图注、正文与结果句中三次不一致

AngII 预防实验，正文写 "the AngII group (n = 17) and the AngII + NGN group ... (n = 13)"，而 Fig. 1d 图注写 "The maximal suprarenal aorta diameter was analyzed using an unpaired t test and is presented as the means ± SEM (n = 12 mice for each group)"。已建立 AAA 的逆转实验，正文写 "naringenin: n = 21 ... vehicle: n = 21"，Fig. 2b 图注写 "n = 18–20 for each group"；vehicle 组 4 只死于破裂后，ex vivo 直径按 "3.143 ± 0.185 mm (n = 17)" 报告，柚皮素组按 "2.015 ± 0.127 mm (n = 21)" 报告。同一个实验的 n 在三处给出三种取值，而且最终两组样本量不等（17 与 21）之后仍用非配对 t 检验。对一项以"直径差"为核心读出的研究，分母不稳会直接改变效应量与置信区间。

### 复合终点把成瘤与破裂压成一个比例

AngII 预防实验的结局是 "The combined endpoint of aneurysm development and aortic rupture occurred in 64.7% of the mice (11/17)"，对照组比 23.1%（3 of 13）。按文本自述，对照组这 11 例里包含 "six mice ... due to thoracic aortic dissection (n = 1) and AAA rupture (n = 5)" 以及 "suprarenal aneurysm formation in 6 ApoE−/− mice"，四类事件被折叠成一个百分比，然后用卡方检验比较（13 与 17，期望频数偏低）。死亡是成瘤的竞争事件，成瘤本身是时间-事件资料，两者都要求生存分析或竞争风险模型；文中既没有给事件发生时间，也没有把成瘤率与破裂死亡率分开报告。柚皮素组的 3 例中 1 例死于破裂、2 例成瘤，构成与对照组并不相同，混算之后两组的差别究竟来自"少成瘤"还是"少破裂"无法拆解。

### 关键阴性结果被标成 P<0.05

巨噬细胞 TFEB 敲除的已建立 AAA 实验，18 只中 9 只成瘤，随机分为 "naringenin: n = 4 ... vehicle: n = 5"，结果句写 "naringenin failed to reduce the diameter of the abdominal aorta compared with those of the control group in TFEBMφKO mice (naringenin vs water 2.16 ± 0.17 mm vs 2.08 ± 0.25 mm, P < 0.05)"。若 P<0.05 成立，"无效"的措辞就与统计结果冲突；若确实无效，就不应附 P<0.05。更麻烦的是方向：柚皮素组均值反而更大（2.16 对 2.08），而文献通常把"保护作用消失"写成两组无差异。同一图组的对照数据还显示 KO 小鼠本身病变更重（"TFEBflox/flox mice vs TFEBMφKO: 1.71 ± 0.19 mm, n = 6 vs 2.39 ± 0.58 mm, n = 13, P < 0.05"），在 4 只对 5 只的规模下，这条"依赖性"证据的精度不足以支撑小节标题 "Naringenin inhibits and reverses AAA via macrophage TFEB"。

### 剂量、暴露与体外浓度之间没有桥接

体内只用一个剂量（"naringenin (50 mg/kg/day)" 灌胃），没有剂量梯度、没有血药浓度或主动脉组织浓度、没有给药后时间曲线。体外用 50、100、200 µM，而结合参数分别是 ITC 的 "Kd value was 30.6 ± 7.99 μM"、荧光偏振竞争的 "IC50 of 1.68 µM"、ITDRF-CETSA 的 "IC50: 2.9 μM"，CETSA 熔点位移为 "from 70 to 75 °C"。四个数跨越近二十倍，而细胞实验常用的 200 µM 比最弱的结合常数还高近一个数量级。文中没有任何一步把 50 mg/kg 的灌胃暴露与巨噬细胞内实际浓度连起来，"体外有效浓度是否生理可达"这一必需环节是空的。对一篇以"天然产物可成药"收尾的论文，这一环的缺席不是细节。

### 组学与在体分选样本的重复性不成立

RNA-seq 写 "n = 3 for each group"，差异基因 "643 genes were upregulated, whereas 374 genes were downregulated"，但没有给 FDR 阈值、没有给差异基因清单（只有 Fig. 3d 热图）、没有沉积号。主动脉巨噬细胞的在体验证更关键：Methods 写 "the abdominal aortas were collected and gathered together within each group then digested into single cells"，即每组把多只小鼠的主动脉合并成一个样本再分选；而 Fig. 3g 图注写 "Totally, 10–15 mice were used in each group in each experiment ... three independent experiments"。合并池得到的是每组一个混合样本，"三次独立实验"是三次合并池的重复，个体间变异被抹掉，以合并样本做组间统计属于伪重复。

### 分组时点与随机化描述不符

Results 写 "12-week-old male C57BL/6 J mice were randomly divided into four groups"，Methods 却写 "On postoperative day 2, the NaCl control group was given water, while the CaPO4-treated mice were divided into three different treatment groups"。前者说术前即四组，后者说术后第二天才分三组给药，随机化的对象与时点两处不同；而 Fig. 1c 图注又把 NaCl 组描述为 "NaCl + PBS-treated plus water gavage (n = 12)"。分组描述不一致会直接影响"随机"这一说法能否被读者接受。

### 无法核实（需补充材料）

CMap 检索所用版本、细胞系、剂量与置换检验结果；受试药物的纳入排除规则；各实验的实际进入分析动物数与中途死亡/剔除清单；AngII 预防实验中 Fig. 1d 图注 n=12 与正文 17/13 的差异来源；柚皮素的血浆与主动脉组织浓度；体内剂量反应曲线；RNA-seq 的 FDR 阈值、差异基因表与数据沉积号；主动脉巨噬细胞分选的每组生物学重复数；人 AAA 与对照动脉各 4 例的来源、诊断与用药——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
