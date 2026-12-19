# CEBPα/miR-101b-3p 通过促进小胶质细胞焦亡加重广州管圆线虫感染所致脑膜脑炎（*Cell Communication and Signaling*，2023）
证据基础：全文（*Cell Communication and Signaling*，2023；DOI: 10.1186/s12964-023-01038-y，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全文没有任何一组的动物数，而关键表型的对照是另一个物种（第一遍发现，最要害）**：统计一节只有"One way ANOVA and student's t test"两句，且把离散度同时写成"standard error (mean ± SD)"；体重（Fig. 2C）与 NSS（Fig. 2D）是同一批动物的重复测量，却按独立两组检验。"miR-101b-3p 抑制后虫周炎症浸润与角质层损伤减轻"这两条最直观的结论，图注写"rats (permissive hosts) were used as controls in E, F"——对照是允许性宿主大鼠，不是 AAV 空载小鼠，物种差异与干预效应混在一起。

2. **"directly bound"超出了报告基因能支撑的范围，焦亡也只测到相关蛋白（第一遍与第二遍共同发现，最要害）**：TF 由 PROMO（82 个）、TransmiR（104 个）与 RNA-seq（107 个差异 TF 中 49 个上调）三者求交，再按"表达量较高"收敛到 CEBPα/CEBPβ；随后只用 3,048 bp 与 2,529 bp 两段做双荧光素酶，既无 ChIP/EMSA，也未突变 JASPAR 预测的 19 个高分位点，却在摘要写"directly bound to the − 6-k to − 3.5-k region"。焦亡的判定依赖总 GSDMD、总 caspase-1 条带与 TUNEL，正文自己承认"TUNEL staining can be used to indicate apoptosis and pyroptosis"，排除凋亡靠一句无统计量的"change slightly"。

3. **伦理与数据可得性两条声明与正文事实冲突（第三遍发现，重要）**：`## Ethics approval and consent to participate` 写"Not applicable."，而方法里写动物实验"approved by the Sun Yat-sen University Committee for Animal Research"，且全文用了 AAV 活体递送；`## Availability of data and materials` 只有"All data … are included in this published article"，但 Fig. 3E 与 Fig. 4D 的结论都建立在 RNA-seq 上，全文无任何登录号。讨论还出现本文从未使用的细胞系 EOMA。

**可信度评级与判断**

评级：**低**。判断：**需修正后引用**。如需引用，只能这样写："该研究在广州管圆线虫感染小鼠中观察到脑内 miR-101b-3p 升高，用 AAV 递送 tough decoy 抑制 miR-101b-3p 后，炎症细胞浸润、TUNEL 阳性细胞与 NLRP3/cleaved IL-1β 信号减少，神经严重度评分与体重下降有所改善；作者并报告在 BV2 细胞中过表达 CEBPα 可上调 miR-101b-3p，2.5 kb 上游片段在报告基因中对该上调有响应。上述结果均为单臂、单剂量观察，对照组设置与统计细节不明。"

理由：这篇的方向性观察是有价值的。广州管圆线虫在人脑内引起嗜酸性脑膜脑炎，非允许性宿主的炎症机制长期缺乏可干预的分子节点，把 miR-101b-3p 提出来并配一个可递送的 tough decoy 方案，至少在思路上给了一个能继续做的抓手；Fig. 1C、1D 用进化树与序列比对说明小鼠 miR-101b 与大鼠、人 miR-101-2 高度同源，这一步为跨物种外推做了铺垫；体内外两条线都做了抑制实验，Fig. 5F 把 CEBPα 过表达与 miR-101b-3p 抑制放在同一组细胞里对照，逻辑是完整的。问题在于证据的闭合程度：n 缺失使所有 P 值无法复核，跨物种作对照使药效无法归因，报告基因被写成直接结合，焦亡只有间接读数，而伦理与数据声明又与正文矛盾。按引用者的实际需要，这篇文章可以支撑"miR-101b-3p 在感染脑内升高、抑制后炎症减轻"这一方向性陈述，但支撑不了"CEBPα 直接结合启动子"与"焦亡通路"这两个更醒目的断言。评级为低，不是否定其观察，而是说明它目前的证据只够作为假说来源。

还需要说明一处分寸：如果只看体内表型部分，Fig. 2C、2D、3A–3D 展示的是一致方向的改善，且用了 NSS 这种可被他人重复的评分量表，这在寄生虫感染模型里并不常见。真正把评级压下来的是三件事叠加——没有 n、对照是另一物种、以及两处与事实冲突的声明。任何一条单独出现都可以通过补实验或补文字解决，三条同时出现则意味着这篇文章在被引用前需要一次系统修订。

另有一层结构性问题值得单独记下：本文所有"焦亡"的实测内容只有五条 Western blot 条带与 TUNEL，而这两类读数都不能把焦亡与凋亡、坏死性凋亡区分开；GSDMD 抗体是否识别 N 端片段、caspase-1 抗体是否识别 p20，全文未交代。也就是说，标题里的"pyroptosis"是从一组表达上调推出的解释，而不是被测定到的过程。这一点与第一、二条核心问题并不重复：即使补齐 n 与对照、即使把"directly bound"改成"activates transcription"，只要焦亡没有被直接测到，标题仍然只能写成"pyroptosis-related protein expression"。

**无法核实清单**

- 每组动物数、随机化与盲法（全文无一处 n）；
- AAV 注射与感染的时间先后、间隔天数；
- TuD 在脑内的实际抑制倍数（Fig. 2B 只有相对值）；
- BV2 细胞 antagomir 的转染效率与敲低幅度；
- RNA-seq 的平台、建库、比对、差异阈值与登录号（全文无 SRA/GEO 编号）；
- 双荧光素酶每组的独立重复次数与内参比值；
- 可溶性抗原的蛋白定量与内毒素水平；
- CEBPα 体内功能缺失实验（无敲除或敲低）；
- miR-101b-3p 在宿主细胞内的靶基因（无 3'UTR 报告基因）；
- Fig. 6 的内容与图注（正文仅一处提及，图注不可见）。

**最关键的三条修改建议**

1. **补齐分母与对照，把物种比较从药效证据里拿掉**：在每位点图中标注每组动物数，明确随机化与 NSS 盲法；用 AAV 空载与 scramble TuD 两组感染小鼠替换 Fig. 2E、2F 中的大鼠对照，把大鼠数据降为"允许性宿主的基线参考"；体重与 NSS 改用重复测量模型或混合效应模型，并报告每个时间点的组间效应量与置信区间。
2. **把"directly bound"降级或补做结合实验**：至少做 CEBPα 的 ChIP-qPCR（针对 − 6-k 至 − 3.5-k 内的 JASPAR 高分位点）、以及在报告基因中逐个突变候选位点；在此之前，摘要与结论应改写为"CEBPα 通过 − 6-k 至 − 3.5-k 区域激活 miR-101b 转录"。焦亡部分应补 caspase-1 活性、GSDMD N 端片段与 IL-1β/IL-18 释放的定量，否则标题中的"pyroptosis"应改为"pyroptosis-related protein expression"。
3. **修正两份声明并交付数据**：`## Ethics approval and consent to participate` 必须填写动物伦理批准号与批准机构，不能写"Not applicable"；`## Availability of data and materials` 必须给出 RNA-seq 的登录号与差异分析参数；同时更正 EOMA 一句、miR-10b-3p 笔误、链霉素 100 mg/mL 单位与 Fig. 5H/Fig. 6 的交叉引用。

DeepSeek
