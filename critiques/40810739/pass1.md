# 胰腺 LGR4 缺失减少 β 细胞质量（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202508858）

## 第一遍：设计与统计

### 以胰岛为统计单位，把上千个胰岛当成上千个样本

Figure 2 的图注写 "Average islet area and distribution of islet area. n = 1176 and 409 islets isolated from Lgr4fl/fl and Lgr4pko mice respectively"。1,176 与 409 是两组小鼠所有切片的胰岛总数，不是动物数。以胰岛为 n 做 t 检验，等于把同一只小鼠的几十个胰岛当作独立观测；同一胰腺内的胰岛在大小、位置与血管化上高度相关，独立单位应是"一只小鼠的平均胰岛面积"。文中其余面板的 n 是 4–6 只，唯独这一处以千计，标准误被压缩一到两个数量级，P 值随之失真。更合适的做法是以小鼠均值为单位，或直接用混合效应模型把"胰岛嵌套于小鼠"写进随机项。

### 数十个终点，几乎全部只用 t 检验

Statistical 部分写 "Statistical significance of differences between two groups and three or more groups (considering only one variable) was analyzed with Student t-test and One-way ANOVA, respectively"，但实际的图注几乎清一色 "by t-test"：Fig. 2、3、4 的十几个面板（胰岛面积、β 细胞面积、α/δ 细胞面积、随机胰岛素、C 肽、胰高血糖素、IPGTT、ITT、空腹血糖、肝糖原基因）都是两组比较，t 检验本身可以接受，问题是同一批动物上做了几十次检验，没有任何多重比较校正，也没有预先指定主要终点。Fig. 5 用了单因素与双因素方差分析，但未说明事后检验方法。每个面板 n 在 4 到 8 之间，个别（如 Fig. 3C 的"percent insulin positive area per pancreas, n = 4"）只有 4 只，检验效能很低，阴性结果（如 GSIS 无差异）不能当作"无效应"的证据。

### 糖耐量试验的禁食方案偏长

Methods 写 "For IPGTT, mice were fasted for 16 h in a clean environment, and then intraperitoneally injected with glucose at a dose of 2 or 1.5 g kg−1 for mice fed with NCD or HFD"。16 小时禁食对小鼠已接近半饥饿状态，会动员肝糖原并压低基础胰岛素，糖耐量曲线因此对肝糖输出比对 β 细胞功能更敏感；同一批数据里另设"6 h fasting blood glucose"与"16 h fasting blood glucose"两个终点，说明作者清楚两种禁食时长测的不是同一件事，却在 IPGTT 上统一用了 16 h。NCD 与 HFD 分别给 2 与 1.5 g/kg 属常规做法，但在长时禁食前提下，两组动物显著的体重差（Figure S3A）会同时影响曲线的起点与峰值，AUC 的组间差异因此混入体型因素。

### 三种 Cre 的对照设置不对称

三套模型分别是 Pdx1-Cre（胚胎 E9.0 起）、Pdx1-CreER 与 Ins2-CreER（成体他莫昔芬诱导），对照均为 Lgr4fl/fl、Cre 阴性的同窝鼠。他莫昔芬本身对 β 细胞有影响，理想对照应是"Cre 阴性 + 同样注射他莫昔芬"。文中只对 Ins2-CreER 做了这一比较，且只测两个终点："No significant decrement in islet number and serum insulin levels was found between these two groups (Figure S5)"；Pdx1-CreER 没有对应的他莫昔芬对照。此外，Pdx1-Cre 在胰腺外还有已知表达（十二指肠、下丘脑等），文中未评估这些部位的删除，而它们恰恰可能影响体重与能量平衡。

### 删除效率没有在 β 细胞层面定量

Figure S1E–G 声称验证了 Lgr4pko 的建立，S1H 声称验证了两株诱导型，但正文只写 "we first established a pancreas-specific Lgr4 knock-out mouse model"，没有给出 β 细胞内 Lgr4 mRNA 或蛋白的下降幅度、也没有给出诱导后的时间进程。删除效率若只有六七成，剩下的 LGR4 足以维持部分功能，"缺失导致 β 细胞质量下降"的效应量就会被低估；反之，若删除同时影响外分泌，表型解释又需另作区分。

### 机制部分依赖单一细胞系与单一 siRNA

Fig. 5、6 全部在 INS-1（大鼠胰岛素瘤）细胞中完成，敲低用一条 "Lgr4 siRNA"（Figure 5A 筛选后固定使用 #3），n = 3，没有回补（re-expression）实验，也没有第二种细胞系或原代胰岛验证。胰岛素瘤细胞与正常 β 细胞在增殖、代谢与应激反应上差异很大，"LGR4 通过 β-catenin-Ccnd1 促进增殖"这一结论在体内只由 Ki67 计数支持，而 EdU 与 CCK-8 都是体外读数。讨论把 "Ki67, EdU, and CCK8 assay" 并列成"体内外一致"，实际上三者分属不同体系。

### 单一性别与体重混杂

Methods 明确 "This study exclusively examined male mice because mainly focus was on the phenotypes upon the challenge of a high-fat diet (HFD), while the body weights of female mice showed a huge variability under this condition"。只做雄性是清楚的限制，但更关键的是：Lgr4pko 小鼠在 HFD 下体重、脂肪量、血清胆固醇、LDL-C 与肝甘油三酯均显著低于对照（Figure S3A–S3J），而进食量未变。体重差这么大，β 细胞质量的组间差异可能部分来自全身代谢状态，而非胰腺内 LGR4 的直接作用。文中没有配对喂养（pair-feeding）实验，也没有按体重分层或协变量校正。

### 无法核实

每组小鼠在各项实验中的确切只数与来源批次；胰岛计数来自几只小鼠、每只几张切片；Cre 介导的删除效率定量；INS-1 的传代数与支原体检测；人体胰岛供者数量与临床资料；TUNEL 与 Ki67 的计数方案及判读者——以上均无法从文本核实。

DeepSeek
