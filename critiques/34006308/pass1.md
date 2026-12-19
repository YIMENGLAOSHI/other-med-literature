# 强迫症小鼠模型的行为特征差异及其相关脑区（*Behavioral and Brain Functions*，2021）
证据基础：全文（*Behavioral and Brain Functions*，2021；DOI: 10.1186/s12993-021-00177-x，PMC 正文 HTML）

## 第一遍：研究方法与统计

### c-fos 的自由度暴露了"三只鼠当九个样本"

"Animals" 一节写 "In the cFos experiment, three mice were used in each group. Three brain slices with different cross-sections were selected from the same brain area in each mouse"。三只鼠乘三张切片，每组九个观测，两组比较的自由度正是 16——与结果中反复出现的 "t(16)" 完全吻合（如 "LO + VO: t(16) = 4.30"、"MO: t(16) = 2.78"、"IPACL: t(16) = 10.63"）。也就是说，统计把同一只小鼠的三张切片当成了三个独立样本。同一动物相邻切片的 c-fos 计数高度相关（同一批灌注、同一套染色、同一只动物的整体活动水平），把它们拆开会让标准误被低估约三倍，P 值随之虚高。全文十余个脑区、三个模型，全部建立在这个自由度上。

### 三十余次 t 检验没有一次校正

三个模型各测约十个脑区，其中 RU24969 组报告了 OFC 的三个亚区（LO+VO、MO）、ACC 的两个亚区（Cg1、Cg2）、PrL、IL、CPu、AcbSh、AcbC、BSTLD、IPACL、 hypothalamus，8-OH-DPAT 组又报告了九个，加上 MCPP 组的阴性比较，比较次数在三十以上。统计一节只写 "The student's t-test was used to compare the statistical difference between two groups in behavioral experiments and immunofluorescence"，没有任何多重比较校正。按 α=0.05 计，三十次独立检验期望产生约 1.5 个假阳性，而文中恰有若干边缘显著值："MO: t(16) = 2.78, p < 0.05"、"IL: t(16) = 2.30, p < 0.05"。这两个"显著"在三十次比较的背景下不构成证据。作者在讨论中用这些区域去对应 OCD 的特定症状维度，校正缺失因此不是技术细节，而是结论的地基。

### NOR 的时间轴与药物时程对不上

"Novel object recognition test" 一节写 NOR 连续三天：第一天适应 5 min，"after 24 h" 熟悉化 10 min，"After an additional 24 h" 测试 5 min。而给药是急性腹腔注射，行为测试在注射后 5 min（RU24969、8-OH-DPAT）或 20 min（MCPP）开始。测试日在注射后至少 48 小时，若只在第一天注射一次，药物早已清除——本文引用的同一课题组前作也报告 RU24969 的行为效应在 12 h 内消退。于是"RU24969 组识别记忆受损"这一结论，要么建立在"药物早已不在"的条件下（那就不可能是药物的急性效应），要么建立在测试日重新给药上（而文中没有写）。两种读法都指向同一个问题：NOR 的实验时间轴与药物时程没有对齐，而这一条恰恰是三个模型共同报告的"记忆损害"的唯一来源。

### 六次行为测试究竟给了几次药，文中说不清

"Experiment 1: behavioral experiments" 写 "different groups of mice received acute injections of RU24969 (10 mg/kg), 8-OH-DPAT (3 mg/kg), and MCPP (0.1 mg/kg)"，随后写 "5 min (for RU24969 and 8-OH-DPAT) or 20 min (for MCPP) after injection, mice were tested in the circling behavior test, self-grooming test, induced-grooming test, open-field test (OFT), marble-burying test (MBT), and novel object recognition test (NOR) on separate days, different behavioral tests were conducted at least 2 days apart"。六个测试分布在不同日期、彼此至少间隔两天，而"注射后 5 min 开始测试"只能对应其中一天。合理的推断是每个测试日重新给药，但文中没有一句说明：没有写给药次数、没有写是否每次都用同一剂量、没有写重复给药是否引起受体脱敏（5-HT1A 受体在重复激动下会快速脱敏，这会直接改变后几个测试的结果）。这是全文最基础的设计信息缺口。

### 运动量差异污染了几乎所有行为读数

三个模型的运动量走向相反：RU24969 组 "the total distance was increased (t(22) = 5.69, p < 0.0001)"，8-OH-DPAT 组 "the total distance was lower in the 8-OH-DPAT group than in the control group (t(21) = 6.67, p < 0.0001)"。而 marble burying 是高度依赖运动与挖掘的行为：跑动少的动物埋的珠子自然少。8-OH-DPAT 组的埋珠数下降（"t(22) = 8.86, p < 0.0001"）与它的运动量下降（t=6.67）方向一致，两者无法分离。转圈同样如此：RU24969 组总距离显著升高，转圈圈数与时长随之升高，而文中没有按距离归一。作者对 RU24969 组埋珠与理毛减少的解释是"probably due to the long-term repeated movement in circles in the cage, and thus ignoring the marbles and reducing the grooming"——这是一个承认了运动混杂的解释，却没有用任何校正去处理它。

### c-fos 的量化方式与取样时点都没有交代

"Experiment 2: immunofluorescence" 写 "2 h after the acute drug injection, the mice were anesthetized"，而行为测试在注射后 5–20 min 进行。c-fos 的诱导窗口与行为观察窗口相差一个数量级，两者不是同一时相的状态，文中却直接把 c-fos 图谱与行为表型对应。量化方式只写 "c-fos expression was analyzed using the ImageJ software"，没有说明是计数 c-fos 阳性细胞、测积分荧光密度，还是测阳性面积占比；没有说明是否减去背景；没有说明每张切片的视野数、放大倍数与选取规则（"Three brain slices with different cross-sections were selected"——"different cross-sections"意味着解剖位置不同，而不同前后位置的同一核团细胞密度本就不同）。c-fos 基线在不同脑区差异极大（文中的 hypothalamus 在对照组就有"robust c-fos expression"），跨脑区比较绝对强度没有意义，而作者在热图中做的正是跨脑区的比值比较。

### 剂量只有一个点，阴性结果靠"未展示的数据"支撑

"Chemicals" 一节写 "Drug doses were selected based on previous dose–response studies"，三个剂量（10、3、0.1 mg/kg）都没有标注来源文献。MCPP 的 c-fos 阴性结果，作者的处理是 "Even after increasing the dose, we obtained the same results (data not shown)"。以未发表、未展示的数据支撑一个关键阴性结论，读者无法核对剂量、例数与统计；而 MCPP 的阴性恰恰是本文"三种模型对应三种脑区激活模式"这一结论的第三根支柱。若 MCPP 在更高剂量下仍无 c-fos 升高，更可能的解释是剂量仍不足、时点不对，或 MCPP 的效应不通过 c-fos 可检测的通路——这三种解释都需要数据，而文中只有一句"data not shown"。

### 无法核实（需补充材料）

每个行为测试是否重新给药、共给药几次、重复给药后的受体脱敏情况；NOR 测试日与给药日的时间关系；c-fos 的量化指标（细胞计数/积分密度/面积）、背景扣除与视野选取规则；每只动物三张切片的解剖坐标；三个药物剂量的文献依据；MCPP 加量实验的剂量、例数与结果；诱导理毛测试中喷水的量、温度与喷洒方式；明暗周期（"lights on at 21:00"）与行为测试时段的关系；行为与组化实验是否盲法；随机化的具体方法；Additional file 1–3 的内容（Fig. S1、Fig. S2、Table S1）。

DeepSeek
