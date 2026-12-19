# TMEM16A 经 WNK1 依赖途径抑制血管紧张素 II 诱导的基底动脉平滑肌细胞迁移（*Acta pharmaceutica Sinica. B*，2021）
证据基础：全文（*Acta pharmaceutica Sinica. B*，2021；DOI: 10.1016/j.apsb.2021.04.013，PMC 正文 HTML）

## 第一遍：实验设计与统计

### 血压数据在方法里测了，在结果里消失了

"Animal model" 一节写得很明确："Systolic blood pressure (SBP) was measured by noninvasive, tail-cuff method (tail-cuff plethysmography, BP-98 A, Softron, Tokyo, Janpan) in conscious mice every week."，也就是说四周里每周都测了收缩压。然而从 Results 开始到 Conclusions，没有任何一处报告 Cre 组与 SMTg 组在 AngII 灌注后的血压数值，也没有报告两组血压是否相当。这不是可有可无的补充数据：本文的体内结论是"TMEM16A 过表达减轻了 AngII 高血压期间的基底动脉重构与迁移信号"，而 TMEM16A 是血管平滑肌的氯通道，过表达完全可能改变血管张力与血压。若 SMTg 小鼠的血压低于 Cre 对照，那么迁移减少、p-MYPT1 降低、integrinβ3 下降都只是血压较低的继发结果，与"TMEM16A 直接抑制迁移信号"无关。方法里既然采了这项数据，结果里不报，读者就只能怀疑这个混杂没有被排除。

### 每组动物数在方法里是 5，在图注里是 6

方法节写 "The animal number used in the experiments are shown in the corresponding figure legends (5 in each group)."，而 Fig. 6C–D 的图注写 "(n = 6 for each group; ∗P < 0.05 vs. Con, #P < 0.05 vs. AngII-cre group, one-way ANOVA, 100 ×)"。同一批动物，方法说五只、图注说六只。Fig. 6E–H 的免疫荧光又是 "(n = 5 for each group)"。四个处理组（Cre 生理盐水、Cre AngII、SMTg 生理盐水、SMTg AngII）乘五或六，总数在二十到二十四之间；文中既没有说明是否有动物在四周内死亡或被剔除，也没有给每组的确切只数。对这种以动物为单位的实验，n 的不一致直接影响对"总 n=20"这一设计的判断，也让事后剔除变得无法排除；这一点在动物实验里尤其要紧。

### "盲法分析"被写成了一件软件

"Statistical analyses" 一节写 "Blinded data analysis was performed using GraphPad Prism 5.0 (GraphPad Software Inc., San Diego, CA, USA)."。盲法是一种操作安排——谁在不知道分组的情况下读数、谁负责揭盲——不是一个软件属性。Prism 不会让分析者失明。文中没有说明切片与 Western blot 的图像由谁采集、由谁定量、分组编码由谁保管、揭盲在何时进行。同样，Transwell 的计数 "the migrated cells per group were repeated in duplicates and quantified by measurement of the light absorbance of crystal violet by microplate reader at 570 nm" 用的是吸光度而不是细胞计数，这种读法对染色均匀性敏感，更需要盲法支撑。

### 划痕实验没有排除增殖的贡献

"Cell migration assay" 写 "a scratch lesion was created in a cross shape on confluent BASMC cultures with a 10 μL pipette tip. After stimulation with AngII for 24 h, three randomly selected fields at the lesion border were examined... The migrated distance for cells was measured from gap closure between 0 and 24 h after stimulation."。划痕闭合在 24 小时内同时受迁移与增殖影响，而 AngII 是公认的促平滑肌细胞增殖刺激。本文的核心表型是"TMEM16A 过表达抑制 AngII 诱导的迁移"，若 TMEM16A 同时抑制增殖，划痕实验的差异就会被误读为迁移差异。可见文本里没有任何增殖读数（CCK-8、EdU、细胞计数）来排除这一点，Transwell 虽比划痕更接近纯迁移，但 24 小时的窗口同样留有增殖空间。两个实验给出一致方向并不能替代对混杂的排除。Transwell 那一侧同样留有空间："A total of 600 μL serum-free medium with or without 67 nmol/L AngII was added in the lower chamber"，上室无血清、下室含 AngII，24 小时后计数，趋化与趋触两种成分本来就分不开，而增殖在 24 小时内的贡献同样没有被单独测过。

### 剂量—效应曲线的 EC50 只有一个点估计

"AngII-induced migration was increased in a concentration-dependent manner. The EC50 = 67.13 nmol/L."，对应 Fig. 1A 的六个浓度（10、20、40、80、160、320 nmol/L）与 n=5。文中只给了 67.13 这一个数字，没有 95% 置信区间，也没有说明拟合模型（四参数 logistic？Hill 方程？）与拟合优度。同一段里 "The dose–effect curve indicated an ED50 at 67.13 nmol/L" 又把它称作 ED50，EC50 与 ED50 在同一处混用。后续所有实验固定用 "67 nmol/L"，这个取整本身无妨，但当 EC50 没有置信区间时，读者无法判断 67 与相邻浓度（40、80）之间的差异是否落在拟合误差之内。

### 免疫荧光的定量方式一句没写

Fig. 6E–H 是体内部分的核心证据：基底动脉切片上 p-MYPT1、p-MLC20、integrinβ3 与 p-FAK 的免疫荧光。方法节对这一步的描述是 "three frozen sections randomly selected in each mouse were blocked with blocking solution... and then incubated with primary antibody overnight at 4 °C... All the images were captured by Zeiss microscopy (Axio Imager Z1, Jena, Germany)"，图注只给 "(n = 5 for each group)" 与 "The bar is 50 μm"。荧光强度如何从图像变成数字——是测量中膜区域的平均灰度、阳性细胞比例，还是积分光密度；是否扣除背景；曝光参数在组间是否一致；是否做过不加一抗的阴性对照——全部没有交代。免疫荧光的强度受曝光、抗体批次、切片厚度与自发荧光影响极大，缺这些参数时，"p-MYPT1 在 SMTg 组降低"这一结论的可重复性只能依赖作者内部的固定流程。同一篇里 Western blot 至少还写了 "quantified with the 1-D gel image system (Bio-Red, Hercules, CA, USA)"，免疫荧光连这一句都没有。

### 无法核实（需补充材料）

AngII 灌注四周后两组小鼠的收缩压数值；每组确切动物数与死亡剔除记录；图像采集与定量的盲法流程；划痕与 Transwell 实验中细胞增殖的对照数据；EC50 的拟合模型与置信区间；Fig. 1A 各浓度点的具体比较方法——正文与可见图注均未提供，本批判无法核实。

DeepSeek
