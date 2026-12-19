# 丰富环境提高 SAMP8 小鼠黑质生长相关蛋白 43 的表达（*Neural Regeneration Research*，2018）
证据基础：全文（*Neural Regeneration Research*，2018；DOI: 10.4103/1673-5374.239447，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 96 只小鼠的分组只在算术上闭合，正文从未给出每组 n

`## Animals` 写"Ninety-six 3-month-old female SAMP8 mice ... All mice were randomly and equally assigned to EE and standard environment (SE) groups"，`## MPTP injection` 又写"Mice were equally and randomly divided into an MPTP group and a 0.9% normal saline solution (NS) group"，于是得到四个组、每组 24 只。此后三处检测各写"eight mice from each group"（RT-PCR）、"eight mice from each group"（免疫组化）、"eight mice of each group"（Western blot），8×3 恰好等于 24。数字能够闭合，但闭合依赖一个从未写出的假设：三项检测各用互不重叠的 8 只。读者无法从正文判断行为学数据来自全部 24 只还是其中的子集，也无法判断 Figure 1 至 Figure 5 各自的 n。免疫组化需要经左心室灌流并取脑固定，一旦某只小鼠被用于灌流，它就不可能再提供新鲜黑质组织做 RNA 与蛋白，因此"同一批 8 只做三项检测"在操作上不成立；作者若确实分了三个亚组，就必须写明，否则每组 n 与随机化单位都无法核对。

### 14 mg/kg 与"等体积 14 mL/kg"在单位上对不上

`## MPTP injection` 写"The MPTP mice were subcutaneously injected in the abdomen with MPTP (14 mg/kg) four times from 8 am at 2-hour intervals. The mice in the NS group received an equal volume (14 mL/kg) of 0.9% saline solution"。这里 MPTP 以 mg/kg 给药、生理盐水以 mL/kg 给药，两个数都写成 14，正文却没有给出 MPTP 溶液的浓度（mg/mL），因此"等体积"无法验证。按 20–23 g 体重计算，14 mL/kg 相当于每只 0.28–0.32 mL 皮下注射，对小鼠而言是相当大的容积；若实际注射的是 14 mg/kg 对应的溶液体积，则远小于此。剂量描述是急性 MPTP 模型最关键的方法学参数之一（总剂量 56 mg/kg、四次间隔 2 小时），单位写错会让其他实验室无法复制，也会影响对损伤程度的判断。同节还没有报告注射期间的死亡率与剔除标准。

### 灌流只用了生理盐水，石蜡包埋前没有固定剂

`## Immunohistochemistry staining` 写"eight mice from each group were anesthetized with 10% chloral hydrate, perfused through the left ventricle with saline, and the brains were embedded in paraffin"。整段没有出现多聚甲醛、4% PFA 或任何固定剂，也没有后固定与蔗糖脱水步骤。仅以生理盐水灌流后直接石蜡包埋，组织会发生自溶与收缩，抗原与形态都无法保真，而本文的 GAP-43 免疫反应性恰恰以"修正光密度值"定量。同段还列出了一抗、二抗、辣根过氧化物酶标记链霉亲和素与 DAB，却没有 3% 过氧化氢封闭内源性过氧化物酶的步骤；在含大量含铁血黄素与过氧化物酶的黑质区域，缺这一步会产生明显背景，直接抬高"修正光密度"。这两处缺失使 Figure 4 的定量结果难以被接受为抗原含量的度量。

### 2×2 设计被拆成一串两两比较，全文没有报告交互项

统计一节写"The escape latency in the place navigation test of the MWM task was analyzed by two-way repeated measures analysis of variance followed by the least significant difference post hoc test. All other data analyses were performed by one-way analysis of variance followed by the least significance difference test."本研究的核心问题是"丰富环境是否减轻 MPTP 造成的损害"，这在 2×2 结构中对应的是环境×MPTP 的交互作用。但结果段逐句给出的都是两两对比："Compared with the SE + MPTP group, escape latencies were shorter in the EE + MPTP group over four consecutive days (P < 0.01)"、"Compared with the SE + MPTP group, GAP-43-ir was greater in the EE + MPTP group (P < 0.01)"。若交互项不显著，这些两两比较就不能支持"EE 削弱了 MPTP 效应"，只能说两个因素各自有主效应。全文五个读出（逃避潜伏期、目标象限时间、mRNA、免疫组化、Western blot）没有一处给出交互项 F 值与 P 值，这使"保护作用"这一核心论断缺了统计上的落点。

### LSD 被用于六次两两比较，没有任何校正

四组之间可形成的两两比较共六对，本文至少报告了其中四对，且在五个独立读出上重复这一套比较。LSD 法不控制族错误率，在四组以上时 I 类错误显著膨胀；作者既未使用 Tukey、Bonferroni 或 Dunnett，也未声明这些比较是预先设定的对照。更麻烦的是，多个读出（行为、mRNA、蛋白、免疫组化）来自同一批动物，彼此相关，却被当作五个独立实验各自检验，没有一处整体校正。在这种结构下，即便所有 P 值都真实计算，读者也无法判断"五个读出全部显著"是效应稳健还是多重检验的累积结果。

### 水迷宫没有可见平台试验，逃逸潜伏期无法与运动能力分开

`## MWM test` 只描述了定位航行（hidden platform）与空间探索（probe test）两部分，没有可见平台（cued）训练。MPTP 直接损害黑质多巴胺能神经元，会造成运动迟缓与游泳速度下降，而逃逸潜伏期同时受学习能力与游泳能力影响。缺了可见平台试验，就无法证明各组在视觉、动机与游泳速度上的基线一致；正文也确实没有报告游泳速度。结果段把潜伏期缩短直接解释为"learning and memory abilities were better"，这一步在缺少运动对照时不能成立。同样，探索试验只报告目标象限与对侧象限的时间百分比，没有报告穿台次数、总游泳距离与贴壁时间，无法排除策略差异。

### RT-PCR 的循环数前后矛盾，且不是定量 PCR

`## RT-PCR` 先写"For amplification of β-actin and GAP-43, the number of cycles was 27 and 30, respectively"，紧接着写"Amplification conditions were as follows: predenaturation at 95°C for 5 minutes, 30 cycles of 95°C for 30 seconds, 54°C for 45 seconds and 72°C for 45 seconds"，条件里只有一个 30 循环。两个说法不能同时成立，读者无法知道 β-actin 究竟跑 27 还是 30 个循环。更基本的是，这里用的是终点 PCR 加琼脂糖凝胶、以条带吸光度比值半定量，属于半定量 RT-PCR，而摘要与结果一律写"mRNA levels"，措辞上等同于定量结果。方法没有给出 RNA 纯度与完整性、逆转录酶与引物量、扩增效率、内参稳定性验证，也没有说明每份样本重复几次凝胶。

### Table 1 只有标题没有引物序列

`## RT-PCR` 写"The primers used are listed in Table 1."，而 Table 1 在正文中只剩一行标题"Primers for reverse-transcription polymerase chain reaction"，没有任何序列、退火温度或产物长度。GAP-43 存在多个转录本，缺序列就无法判断引物落在哪个外显子、是否区分剪接变体，也无法排除引物二聚体造成的假阳性条带。对于一篇以"某基因表达升高"为唯一分子结论的论文，引物信息缺失等于把最核心的测量工具藏了起来。

### 免疫组化的取样与定量方式没有随机化与盲法保障

`## Immunohistochemistry staining` 写"Three sections were selected from each mouse, and a visual field on one side of the substantia nigra compacta was randomly selected from each section. The corrected optical density value of GAP43-ir was determined and the mean value obtained."每只小鼠 3 张切片、每张切片 1 个视野，合计 3 个视野代表一只动物的黑质；黑质致密部在前后轴上的多巴胺能神经元分布并不均匀，3 个视野的抽样误差可能大于组间差异。修正光密度依赖染色批次、切片厚度与曝光，本文没有说明各组切片是否同批染色、是否由对分组不知情的人员测量、是否有省略一抗的阴性对照。GAP-43 是膜与轴突相关蛋白，而正文描述阳性信号位于"细胞质"，这一描述与蛋白定位不符，提示判读标准本身需要交代。

### 无法核实（需补充材料）

MPTP 溶液浓度与注射体积；注射后 24 小时内的死亡率与任何剔除；每组进入行为学分析的动物数；三套分子检测是否使用互不重叠的动物；固定剂种类与灌注流程；免疫组化的阴性对照、抗原修复与内源性过氧化物酶封闭；Western blot 的分子量标记、重复次数与曝光条件；GAP-43 引物序列；行为学测试是否由不知情者操作；丰富环境在 MPTP 注射期间与行为测试期间是否继续维持。以上信息正文均未提供，本批判无法核实。

DeepSeek
