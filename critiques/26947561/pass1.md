# TRPV4 表达上调恢复老龄大鼠肠系膜动脉受损的血流依赖性舒张（*Scientific Reports*，2016）
证据基础：全文（*Scientific Reports*，2016；DOI: 10.1038/srep22780）

## 第一遍：研究方法与统计

### 全文只有一种统计工具，而设计是 2×2 析因

Statistical analysis 一节共两句，核心是 "Student's t-tests were used for comparisons of means from two groups, with P values less than 0.05 deemed significant"。但 Fig. 6 的病毒递送实验是年龄（3 月龄/22 月龄）× 处理（lenti-GFP/lenti-TRPV4）的 2×2 结构，四格各 "n = 6"，图注只写 "*P < 0.05, lenti-GFP (Control) vs. lenti-TRPV4 (Lenti-V4) viral vector-treated vessels"。作者在老龄组内比较（Fig. 6A–D），在年轻组内做同样比较（Fig. 6E、6F），随后把"老龄组显著、年轻组不显著"读作"TRPV4 只在老龄血管起作用"。这是把两次独立检验的显著性差异当成交互作用；要支持该命题需要一个 age × treatment 交互项。"did not significantly affect" 只是未能拒绝零假设，在 n = 6 下没有等效性检验，不能当作"确实没有效应"，而摘要正是靠这一格支撑"年龄特异"的叙述。换言之，全文最核心的"只在老龄起作用"这一判断，落在一次未拒绝零假设的检验上，而作者没有给出任何效能计算来说明 n = 6 能排除多大的效应。

### 每个 n 都没说清统计单元是鼠、血管还是培养孔

Fig. 1 图注 "Values are mean ± SE (n = 5–6)"，Fig. 2 写 "n = 4–7"，Fig. 3 写 "n = 5–7"，Fig. 5 写 "n = 7–8"，Fig. 6 写 "n = 6"，Fig. 7 写 "n = 4–6"，Fig. 8 写 "n = 5–6"，Fig. 4 写 "Mean ± SE (n = 3)"。全文没有一处交代一个 n 代表一只大鼠、一段三级肠系膜动脉，还是一次独立原代消化。压力肌动图通常从一只鼠取多段血管，若把同鼠的多段血管当独立观测，标准误会被系统性压小；原代 MAEC 若同批消化分孔培养，孔间也不是独立重复。Methods 只给出 "male Sprague Dawley rats (weight: 250–300 g; aged: 3 or 22 months)"，未给每组动物数，也未给每只鼠贡献几段血管，读者无法自行还原自由度。SE 与 n 的区间写法还掩盖了一个事实：同一张图里不同数据点可能来自不同数量的动物，柱状图上的误差线因此不是同一个精度估计。

### 拮抗剂的浓度全文缺失，选择性无法评估

Results 用 "the TRPV4 antagonist RN1734" 压低了血流诱导的舒张与 Ca²⁺ 升高（Fig. 2），但 RN1734 的浓度、预处理时长与溶剂对照在全文任何位置都没有出现；Methods 的 "[Ca²⁺]i measurement" 与 "Vessel diameter measurement" 两节只写了 4α-PDD 5 μM、Phe 1–3 μM，连 DMSO 载体对照也未提及。TRPV4 拮抗剂在高浓度下会失去通道选择性并影响内皮活性，没有浓度就无法判断 Fig. 2 的抑制是药理阻断还是细胞损伤。同样的问题在激动剂一侧：4α-PDD 是佛波醇酯类化合物，5 μM 已进入非选择性区间，作者既未做浓度梯度，也未用第二种激动剂或 siRNA 交叉验证，Fig. 3 的"反应减弱"因此无法与"通道数量减少"唯一对应。更关键的是，RN1734 只在年轻血管上用过（Fig. 2），老龄血管从未接受过同一阻断处理，因此"老龄组的残余反应是否仍由 TRPV4 承担"这一问题在本文中完全没有数据。

### 递送 72 小时即测功能，恢复可能落在急性窗口里

Methods 写 "Lenti-TRPV4 or lenti-GFP vector virus (1.0 × 10⁷ copies) were intravenously injected in young and aged rats. Third-order mesenteric arteries were dissected from the rats 72 hrs later"。全身静脉给药、无内皮特异启动子、72 小时取材，三个条件叠加后观察窗正好落在载体引起的内皮炎症与通透性改变最活跃的时段。作者确认转导成功的方式只是"在内皮层看到 GFP 荧光"（Supplementary Fig. 2A），既无内皮标志物共染的定量，也无平滑肌层或其他器官的阴性证据，因此"表达恢复"很可能同时伴随非内皮细胞的转导。72 小时也不构成稳定表达状态：没有多次给药，没有更长时点的观察。作者也未报告注射病毒后动物的体重、活动或炎症指标，无法判断这一窗口内的"恢复"是否混入了非特异效应。

### 表达量测的是培养 3–5 天后的细胞

Methods 交代原代 MAEC "cultured at 37 °C with 5% CO2 for 3–5 days"，免疫印迹与免疫荧光都用这批细胞（Fig. 4），一抗为 "anti-TRPV4 antibody (1:200, Santa Cruz)"，内参 β-tubulin 同为 1:200。原代内皮在塑料表面培养数日会丢失部分在体表型，TRPV4 这类机械敏感通道尤其受剪切历史与传代影响，因此两组蛋白差可能反映"离体后下调速度不同"，而非在体表达水平不同。全文没有用新鲜分离血管或组织裂解液复核，也没有 TRPV4 缺陷组织作抗体特异性对照，Fig. 4C 免疫荧光的阴性对照仅为 "omission of primary antibody"，且该图只作定性展示，未给荧光强度统计。n = 3 的两组比较本身也几乎不可能检出中等差异：以常规的批间变异估算，三次独立培养的灰度比值很难把 30% 以下的差别做到 P < 0.05。

### NO 由荧光探针推断，缺 NOS 对照

Fig. 5 与 Fig. 8 的"NO production"全部来自 DAF-FM DA 的 F1/F0 比值与 "area under the curve (AUC) measured from the addition of 4α-PDD to 180 s"，Methods 写 "MAECs ... were loaded with 2 μM 4-amino-5-methylamino-2′,7′-difluorofluorescein (DAF-FM DA)"。DAF 类探针的荧光产物同时受活性氧、pH 与光照影响，要把它读作 NO，至少需要 L-NAME 预处理、eNOS 敲低或无钙条件下信号消失三者之一，本文三项皆无。探针信号也没有用 NO 供体或浓度标准曲线换算成摩尔量，因此"NO 生成减少"只在相对荧光单位上成立。从钙信号到 NO、再到平滑肌舒张的推断，因此缺了可验证的中间环节。若要保留"NO 生成减少"的表述，最低限度是在同一批细胞上加 L-NAME 预处理，证明 4α-PDD 引起的荧光升高可被 NOS 抑制所取消。否则"NO"只是探针读数的代称，Fig. 5 与 Fig. 8 的"恢复"也就只能读作荧光恢复。

### 剔除标准写得清楚，剔除数量与盲法没有

Methods 有一段值得肯定的质量控制："Intact vessels failing to achieve at least 80% of the maximal relaxation average were assumed to be damaged and were discarded"，先用 1 μM 乙酰胆碱验证内皮活性。但全文没有报告共取多少段血管、剔除几段、每只鼠贡献几段；也没有分组随机化、测量者盲法与样本量依据。血管外径由 CCD 连续记录、MyoView 读数，若测量者知道分组，"预收缩至 60%"是否达标的判断会带主观性；同一只鼠的多段血管如何分配到不同处理（是否配对）也未说明。对一篇以舒张幅度差为核心结果的论文，损耗、分配与盲法的缺失直接影响效应量的可信度，也使"n = 4–7"这种带区间的写法难以解释：区间本身说明各图补齐样本的程度不同，却没有任何一句说明为何参差。

### 无法核实（需补充材料）

每组大鼠数量与每鼠取材段数；RN1734 的浓度、溶剂与预处理时间；4α-PDD 的浓度-反应曲线；病毒滴度、内皮转导效率的定量与平滑肌层转导情况；新鲜组织中 TRPV4 蛋白水平；DAF-FM 信号的 L-NAME 敏感性与摩尔换算；被剔除血管的数量；随机化与盲法记录；原始压力曲线与钙成像原始帧——正文与所据文本所列补充材料（Fig. S1–S3）均未提供，本批判无法核实。

DeepSeek
