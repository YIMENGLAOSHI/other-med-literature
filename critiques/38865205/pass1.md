# 模拟尼帕病毒生命周期的新型转录复制competent病毒样颗粒系统（*Emerging Microbes & Infections*，2024）
证据基础：全文（*Emerging Microbes & Infections*，2024；DOI: 10.1080/22221751.2024.2356144，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 全文只有一种检验，而比较的组数最多的图有十四个组

`Statistical analysis` 一节的全部内容是"The statistical analysis was performed using Graphpad Prism 8.0 software. For numerical results, student's t-test was used to compare the difference between two groups. Statistical significance was established when P < 0.05"。而 Fig 5 的比较结构是：12 个 N 点突变体（K178A、T181A、R192A、R193A、Q199A、Q200A、Y258A、Q319A、P324A、S344A、M345A、L348A）+ 野生型 + ΔN 对照，共 14 组，每组三个重复。用两组 t 检验逐一与野生型比较，等于做了 13 次未校正的比较；在 α=0.05 下，仅凭偶然就会出现一次"显著"。Fig 5F 用星号标出的正是这些逐对比较的结果，其中"T181A、P324A、M345A、L348A 显著增强子代病毒产量"这一反直觉结论，恰恰最容易由多重比较产生。正确做法是单因素方差分析加 Dunnett 校正，或以野生型为参照的混合效应模型。

### IC50 用的是"激动剂"模型

在 `Neutralization assays with trVLP-NiV` 与 `Evaluating the anti-NiV activity of antiviral agents` 两节里，IC50 的拟合方法都被写成"non-linear regression (log(agonist) vs normalized response (variable slope) EC) in triplicate wells using GraphPad Prism 8.0"。抑制剂的剂量-效应应当用"log(inhibitor) vs normalized response"模型；"agonist"模型在 GraphPad 中默认输出的是 EC50（向上或向下拟合由数据决定），用它来命名 IC50 在软件层面就是把抑制曲线当作激活曲线处理。对一条单调下降的抑制曲线，两种模型往往给出相近的数值，因此这未必改变 IC50 的大小；但它说明作者没有核对过拟合设置，而本文报告的六个 IC50（ribavirin 3.39 μM、remdesivir 0.03 μM、IFN-α 42.21 pg/mL、IFN-β 178.90 pg/mL、nAH1.3 9.61 ng/mL、1A9 0.12 ng/mL、tunicamycin 1.02 μg/mL）都是这一设置下的产物。

### TCID50 的阳性判定是一个没有验证的阈值

`TCID50 measurements of trVLP-NiV` 一节写"wells with an RLU equal to or higher than 5 times of the average RLU of the NC wells were considered positive"，随后"Based on the positive and negative rate in each dilution, 50% tissue culture infectious dose (TCID50) of the trVLP-NiV was calculated using the Reed–Muench method"。这里有两点需要追问。第一，"5 倍阴性对照均值"是一个人为设定的截断，正文没有给出这个倍数下的假阳性率与假阴性率，也没有给出阴性对照 RLU 的分布（只给了均值）。在高稀释度下，RLU 的分布往往右偏，用均值的 5 倍作阈值会随批次漂移。第二，Reed–Muench 原本用于以细胞病变为终点的滴定，本文把它用于报告基因读数，这本身可以接受，但需要说明"阳性"与"感染"之间的对应关系是否被独立验证过（例如同一批样品同时做 RLU 与免疫荧光计数）。全文的滴度值（5 × 10^5、200、5 × 10^3、2.5 × 10^3 TCID50）都建立在这个未验证的阈值上。

### 高通量筛选：单浓度、单位混用、每个化合物一孔

`High-throughput screening (HTS) of anti-NiV compounds` 一节的方案是"a small natural product library of 100 compounds plated in a 96-well format was screened at 10 μM or 10 μg/mL"。三点需要指出。其一，"10 μM 或 10 μg/mL"是两种不同的计量方式，同一块板上不同化合物实际接受的摩尔浓度可能相差数倍（取决于分子量），剂量并不齐同。其二，正文没有说明每个化合物做了几个复孔；Fig 7A 的图注写"Each dot represents a compound"，读起来是一孔一个化合物。单孔初筛在没有复孔的情况下，一个偶然的高抑制值就会被当成命中。其三，"using 70% inhibition as the cut-off"是一个没有依据的截断，正文没有给出该阈值下的假阳性估计。Z′-score 0.72 只给了一个数字，没有给阳/阴性对照的均值、标准差与板间变异，读者无法判断这块板的质量是否稳定。

### 病毒颗粒的定量没有 DNase 处理

Fig 7C 的做法是"the viral copies in cell supernatants were determined by RT-qPCR"，用以论证"tunicamycin 不影响病毒颗粒产生"。上清中直接做 RT-qPCR 时，若无 DNase I 预处理，残留的质粒 DNA（转染的 pNiV-MG-RLuc）与输入病毒的 RNA 都会被计入，从而把"颗粒数"变成"核酸总量"。方法一节对 RT-qPCR 的描述只写了 RNAiso Plus 提取、随机引物或链特异引物逆转录，没有任何 DNase 步骤。这一点直接影响 Fig 7C 与 Fig 7D 的配对解释：只有当上清中的信号确实代表新合成的、被包装的 MG RNA 时，"颗粒数不变而感染力下降"才能推出"tunicamycin 降低子代病毒感染力"这一结论。

### 遗传稳定性只用 Sanger 读了一个共识序列

`trVLP-NiV minigenome has stable genetic characteristics` 一节的证据是"the MG sequence of P5 trVLP-NiV was determined by Sanger sequencing ... the MG length of P5 trVLP-NiV was consistent with that of the reference MG sequence (7488 bp)"，结论是"shared 100% homology with the reference MG sequence"。两处需要追问。第一，Sanger 测序得到的是群体共识序列，无法发现占比低于约 15–20% 的变异；对一个要论证"不会自发重组出致病病毒"的安全性问题，这恰恰是最需要灵敏方法的地方，深度测序（例如每样本 10^4 以上覆盖度）才是合适的工具。第二，5 代传代、7,488 bp 的基因组做到 100% 一致，在病毒聚合酶的错误率下是相当罕见的结果；它可能真实（MG 不含 L，复制由细胞提供的 L 完成，且 5 代扩增有限），也可能提示被测序的模板实际是转染残留的质粒而非 P5 颗粒的 RNA。作者没有提供任何能区分这两种情况的对照（例如以 P0 质粒作模板的平行测序、或 RT 阴性对照）。

### 无法核实（需补充材料）

每张图的独立实验次数（图注只写 N = 3，未说是一次实验的三个复孔还是三次独立实验）；TCID50 阈值 5 倍的验证数据；HTS 每个化合物的复孔数与板间 Z′ 值；RT-qPCR 是否做 DNase 处理；P5 MG 的测序覆盖度与是否做过深度测序；N 突变体的蛋白表达定量（只有 Western blot 图）；N 质粒的剂量-反应。以上信息缺失使本文多处"显著性"无法复核。

DeepSeek
