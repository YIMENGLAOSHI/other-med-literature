# IL-33/ST2 经 CCL2 信号并激活 TRPV1 与 TRPM8 驱动炎性痛（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-08119-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 敲除品系的基因型在方法与正文之间对不上

`Animals` 一节写"IL-33–deficient (IL33 +/−) mice and ST2-deficient (ST2+/−) mice with C57/6 J as genetic background were gifted by Dr WL. Mi at Shanghai Medical College, Fudan University and were in-house breaded"。方法给的是杂合子（+/−），而正文与图注一律使用"IL-33−/−""ST2−/−"。这两者不是同一件事：杂合子只缺失一个等位基因，蛋白表达通常仍保留一半，用它论证"该分子为疼痛所必需"会把效应量稀释；若实际实验用的是杂合互交得到的纯合子，方法就应当写明繁育方案、基因型鉴定比例与所用子代。`Mouse genotyping` 一节列了三对引物却未说明野生型、杂合与纯合各自的条带大小，读者无法判断 `Fig. 1J–M` 与 `Fig. 2` 里的小鼠究竟属于哪一基因型。

### 同一药物的剂量在正文、方法与图注三处不同

ST2 中和抗体的剂量在结果叙述里是"1 μg/10 μL"，在 `Drug treatment in pain models` 里是"ST2 neutralizing antibody (0.5 μg/10 μL, MAB10041, R&D)"。TRPV1 拮抗剂 capsazepine 更混乱：结果一节写"capsazepine, CPZ,1 μg/20 μL"，方法一节写"intraplantarly injected (0.3 μg/20 μL,1 μg/20 μL)"，而 `Fig. 6` 图注的显著性说明写"(0.5 μg CPZ in (G) or AMG2850 in (H))"。同一个化合物出现 0.3、0.5、1 μg 三个数，读者无法判断 `Fig. 6G` 的热痛觉曲线对应哪一剂量。氯膦酸脂质体的给药途径同样如此：方法写"intraperitoneal injected once a day for two days"，`Fig. 5` 图注写"Depletion of macrophages by intraplantar injection of Clodronate liposome (i.p: 200 μl)"，前半句说足底注射、括号里又写腹腔，两种途径对巨噬细胞清除的范围完全不同。

### 机械痛与热痛的反应在药理上彼此矛盾

`Fig. 4A` 与 `Fig. 4E` 都显示 CCR2 拮抗剂 INCB3344"does not affect mechanical allodynia"却显著减轻热痛觉过敏，作者据此把 CCL2/CCR2 的贡献限定在热痛。但同一篇论文的 `Fig. 6L` 明确显示足底注射 CCL2（200 ng/20 μL）可以诱发"robust mechanical"痛觉过敏，而 IL-33 本身也引起机械痛觉过敏（`Fig. 1A, C`）。若 CCL2 能引起机械痛、IL-33 的机械痛又依赖 CCL2，那么阻断 CCR2 就应当削弱机械痛；三者不能同时成立。可能的解释有两个：CCL2 注射用的是外源重组蛋白、浓度远高于内源水平，激活了非 CCR2 通路；或者 IL-33 引起的机械痛由 CCL2 之外的中介承担。无论哪一种，都说明"IL-33-CCL2 轴"在机械痛这一维度上并未闭合，而摘要写"Blocking CCL2 receptor (CCR2) attenuates IL-33-induced and CFA-induced thermal hyperalgesia"，把结论收在热痛上，实际上回避了这个矛盾。

### 临床样本的分母、性别与年龄三重不匹配

`Human samples for qRT-PCR` 一节写"10 female late OA patients and 9 (6 male and 3 female) non-OA patients ... were recruited"，随后"3 OA patients and 3 non-OA patients who have ever used analgesic drugs were excluded for qPCR testing"。按此推算，进入 qPCR 的应是 7 例 OA 与 6 例非 OA，而 `Fig. 4I–K` 的图注一律写"n = 6 patients"。OA 组全部为女性、年龄 51–95 岁，对照组男女混合、年龄 25–60 岁，两组在年龄与性别上完全不匹配，而 IL-33 与 CCL2 的滑膜表达都可能随年龄与性激素变化。组织来源也不同：OA 组标本来自关节置换，对照组来自半月板或前交叉韧带损伤手术，取材部位、炎症背景与机械负荷都不一样。`Fig. 4K` 的相关分析只有 6 个点，却要支撑"IL-33 与 CCL2 在 OA 滑膜中正相关"这一结论。

### 免疫荧光的统计单位仍是切片与视野

`Fig. 5` 的共定位定量全部是"n = 3 mice"，百分比从 17.41% 升到 33.80%（中性粒细胞）与 29.54% 升到 48.65%（巨噬细胞），每个百分比背后只有 3 只动物、每只若干视野。`Statistics and reproducibility` 一节只说"For immunofluorescence, data were analyzed by one-way ANOVA with Bonferroni post-hoc correction or unpaired t-tests"，没有说明是以动物均值还是以视野为统计单位。若是后者，则与切片数的伪重复问题相同；若是前者，n = 3 时 Bonferroni 校正后几乎不可能达到显著。`Fig. 6I, J` 的 DRG 中 TRPV1 阳性神经元计数同样是 n = 3，且只报阳性个数、不报总神经元数，无法排除"切片本身神经元密度不同"。

### 电生理的剂量与分组命名不自洽

`C-fiber-evoked field potentials recording` 一节写 CCL2 用"1 ug/100 μL"，TRPV1 拮抗剂"100 ug/100 μL"、TRPM8 拮抗剂"30 ug/100 μL"、CCR2 拮抗剂"1 ug/100 μL"，而行为学里 CCL2 是 200 ng/20 μL，两者相差约五倍。`Fig. 6O` 报告 IL-33 组为"103.73 ± 9.54 %"、PBS 组为"123.77 ± 7.78 %"，n = 5 rats；`Fig. 6P` 却把 CCL2 单独处理的组称作"PBS group"（252.86 ± 16.51 %），n = 3 rats。同一图的两个面板对同一对照使用了不同名称，而 `Fig. 6P` 的比较对象是"PBS group"还是"CCL2 组"直接决定"拮抗剂阻断了 LTP"这一结论是否成立。电生理只做 LTP 幅度，没有记录配对脉冲比或膜电位，无法区分突触前与突触后机制。

### 行为学没有基线，读数取哪一次也不清楚

`Behavioral testing for nociception` 一节写"Paw withdrawal threshold was tested 3–5 times with at least 3 min intervals between each stimulation"，`Cold allodynia test` 一节写"Three measurements were performed for each mouse, with 5 min intervals ... The mean of three measurements was calculated"。前者只说测 3–5 次，没有说最终取均值、最小值还是第一次；后者明确取三次均值。同一篇论文对两种读数采用不同的汇总规则，而 PWT 汇总方式的选择会直接改变"阈值下降"的幅度。更关键的是，`Animal models for pain` 一节把读数时点定在"at 4 h post injection"，全文没有注射前的基线测量：`Fig. 1` 的所有比较都是组间比较（PBS 组对 IL-33 组），而不是同一只动物注射前后的变化。组间比较要求两组的基线阈值相同，而 C57BL/6 不同批次小鼠的机械阈值本就有差异，缺基线就无法排除分组时的偶然不均。

### 无法核实（需补充材料）

IL-33−/− 与 ST2−/− 小鼠的实际基因型（纯合或杂合）与繁育方案；ST2 中和抗体的真实剂量（1 或 0.5 μg）；capsazepine 在 `Fig. 6G` 中使用的浓度；氯膦酸脂质体的给药途径（腹腔或足底）；进入 qPCR 的人体样本数（6 或 7）与排除明细；`Fig. 6P` 各组的给药组合；LTP 记录的动物数与基线稳定性；所有行为学实验的样本量估算依据。以上在 PMC 正文 HTML 与可见图注中均无法核实。

DeepSeek
