# 杏仁核 mGluR5 调控恐惧记忆泛化（*Frontiers in behavioral neuroscience*，2023）
证据基础：全文（*Frontiers in behavioral neuroscience*，2023；DOI: 10.3389/fnbeh.2023.1072642，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 同一张图注里出现三组互不相容的自由度

Fig. 2 的图注先写"(A) c-Fos immunofluorescent in the amygdala (4 mice in each group)"，接着在同一句里给出三个亚区的方差分析：BL 是"F2,9 = 18.34"、LA 是"F2,56 = 18.45"、CE 是"F2,45 = 10.42"。

三组、每组 4 只，误差自由度应当是 9（12−3）。BL 的 9 对得上，LA 的 56 对不上，CE 的 45 也对不上。F2,56 意味着误差项有 59 个观测，F2,45 意味着 48 个——与"每组 4 只"差了十倍以上。同一批脑片不可能同时给出这三种 n。可能的解释是每个亚区取了不同数量的切片或视野、以切片而非动物为统计单位，但图注没有一句说明，正文也没有。

这不是标注瑕疵。若统计单位是切片/视野，那么四个动物被拆成几十个观测，伪重复会让所有 P 值严重偏小；若统计单位是动物，那么 LA 与 CE 的 F 值算错了。两种情形对应两种完全不同的证据强度，而读者无法判断属于哪一种。

### 同一次比较在图注里给了两个互相矛盾的 P 值

Fig. 4B 的图注写："8 h, one-way ANOVA, mGluR5-dimer, F2,9 = 6.823, p = 0.0157, multiple comparison, Fisher's LSD test, p[Control vs SS] = 0.4347, *p[Control vs SS] = 0.024, **p[WS vs SS] = 0.0064"。

同一个"Control vs SS"被报了两次，一次 0.4347（不显著），一次 0.024（显著并带星号）。总数是三个组，两两比较只有三个格子，现在列了四个，其中一个被重复。合理的推测是第一个应写"Control vs WS"，但没有依据可证。

正文对同一个时点的描述是"the level of S2 mGluR5 dimer in the SS group showed a significant decrease compared with the other two groups"。若 Control vs SS 真的是 0.4347，这句话就不成立。三处（图注第一值、图注第二值、正文）互相打架，而这是全文时间进程曲线的中点。

### MPEP 的实际给药量是每侧约 3.2 ng，且没有任何靶点占用的证据

`2.4. Drug infusion` 写 MPEP"dissolved in saline at 0.016 mg/ml"，"infused 30 min before CFC training at a rate of 0.1 μl/min for 2 min"。按这三个数算，每侧注入的体积是 0.2 μl，质量是 0.016 mg/mL × 0.2 μL = 3.2 ng。

3.2 ng 是一个非常小的量。全文没有给出这个剂量从何而来：没有剂量梯度，没有阳性对照（例如先用一个已知有效的剂量复现文献结果），也没有任何靶点占用的直接证据（没有测 MPEP 注入后杏仁核内 mGluR5 下游信号的变化）。于是 Fig. 6 的全部行为差异都建立在一个未经确认"是否真的抑制了 mGluR5"的操作上。

同一节还有一处器械层面的问题：注射器是"1000-ul microliter syringes"，用它推 0.2 μl，只占满量程的万分之二。即便泵的精度足够，管路死体积（"polyethylene tubing"长度未给）与 2 分钟的输注时间也足以让实际进入组织的量偏离名义值。

### CNO 的剂量根本没有出现

`3.3` 写"We expressed the human M4 muscarinic (hM4) receptor in the amygdala (Figure 3A). Clozapine N-oxide (CNO) was injected intraperitoneally 30 min before a SS CFC training."。

全句没有剂量、没有体积、没有溶剂、没有注射体积与体重的关系。hM4Di 实验的全部结论（"inhibition of the amygdala significantly impaired conditioned fear memory but had no significant effect on the level of fear memory generalization"）都依赖这一个未报告的参数。同时"control virus"是哪一种也没有说——是 mCherry 空载，还是只有荧光蛋白的对照？病毒滴度、血清型、注射体积（只有 AAV 段写了"100 nl of AAV solution per side"，未说明用于 hM4Di 的是否同一批）均未给出。

### 主效应不显著，事后比较却给出 p<0.0001

Fig. 3B 的图注是"(two-way ANOVA, F1,14 = 2.25, p = 0.1558, Tukey's multiple comparisons test, ****p2[CS+, CTR vs hM4Di] < 0.0001)"。

整体的 F 检验 p=0.1558，交互或主效应不显著，而事后比较在同一批数据上给出 p<0.0001。在标准的方差分析框架里，主效应不显著时不做事后比较；即使做了，事后 P 值也不可能比整体检验小四个数量级——除非事后比较用的是合并误差项之外的另一种方差估计，或者这一格实际上来自另一个模型。图注没有交代。

同样的结构在 3D 里没有出现（"F1,13 = 13.64, p = 0.002"与"**p[cs+] = 0.007"是一致的），说明作者并非一贯如此，Fig. 3B 这一处大概是笔误或模型混用。但它是"抑制杏仁核损害恐惧记忆"这一结论的第一张图。

### 麻醉剂量、动物数量与检验方法的三处硬伤

`2.2. Surgery` 写"Mice (22–28 g), anesthetized with sodium pentobarbital (10 mg/kg, i.p.)"。10 mg/kg 的戊巴比妥钠对小鼠是亚麻醉剂量，通常用于镇静而非开颅与立体定位固定所需的麻醉深度（常用量在 40–50 mg/kg 量级）。剂量写错或写漏的可能性都存在，但按字面读，手术条件不成立。

Fig. 1 的动物数同样对不上：图注写"(15 mice in each group)"，三组即 45 只，而"(two-way ANOVA, F2,43 = 33.45)"对应的误差自由度是 43，即总观测 46；同一图的 DI 比较是"(unpaired two-tailed Student t-test, Two-tailed, t = 2.129, df = 29)"，对应两组共 31 只。45、46、31 三个数无法同时成立。

`2.8. Statistical analysis` 写"one-way ANOVA followed by a Turkey's multiple comparison or a Fisher's LSD test"。三组比较用 Fisher's LSD 而不做任何校正，是已知的宽松做法；同一篇文章里 Tukey 与 LSD 混用，也没有说明各自用于哪些比较。全文的比较次数（七个主图、若干补充图、每个图内多个亚区与多个时间点）远超四十次，没有任何多重比较控制。

### 无法核实（需补充材料）

Fig. 2 中 BL、LA、CE 三个亚区各自的动物数、切片数与视野数，以及统计单位究竟是动物还是切片；Fig. 4B 图注中重复的"Control vs SS"哪一个是笔误；MPEP 的剂量选择依据、既往文献中的有效剂量、以及是否有靶点占用的生化验证；CNO 的剂量、溶剂与对照病毒的种类；hM4Di 组与对照组的病毒滴度与感染效率；Fig. 1 三组的实际动物数；戊巴比妥钠的真实剂量；立体定位坐标相对 bregma 的正负号；CHX 的给药时点与给药后到训练开始的间隔；以及 S2/P2 组分的纯度验证（有无突触体标志物与胞质标志物的交叉污染检查）。以上决定了本文每一个行为差异能否归因于所声称的分子操作，正文与图注中均无。

DeepSeek
