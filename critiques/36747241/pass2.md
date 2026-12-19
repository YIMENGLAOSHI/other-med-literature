# CEBPα/miR-101b-3p 通过促进小胶质细胞焦亡加重广州管圆线虫感染所致脑膜脑炎（*Cell Communication and Signaling*，2023）
证据基础：全文（*Cell Communication and Signaling*，2023；DOI: 10.1186/s12964-023-01038-y，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 因果链的四环里，三环没有遗传学缺失的支撑

本文要证的链条是：感染 → CEBPα 升高 → miR-101b-3p 升高 → 小胶质细胞焦亡 → 炎症 → 神经症状。in vivo 只有一次干预，即 AAV 递送 TuD 抑制 miR-101b-3p。CEBPα 的"上游"地位来自报告基因与表达共变（Fig. 4C 中 miR-101b-3p 与 RCL1 的关系被作者自己写成"positively associated but not significantly so"）；"小胶质细胞"这一细胞归属来自 Iba1 与 CEBPα 的共定位（Fig. 5A）；"焦亡"来自一组蛋白条带与 TUNEL。三环之中没有任何一环用 CEBPα 的条件性敲除、小胶质细胞特异性敲低或 NLRP3/GSDMD 的阻断在体内被切断。因此实验能支持的最强命题是"过表达 CEBPα 足以在 BV2 中提高 miR-101b-3p、并伴随焦亡相关蛋白升高"，而不是"CEBPα 在体内为必需"。

### 把 TUNEL 当作焦亡的读数，等于用共享终点替代机制终点

正文自己承认"TUNEL staining can be used to indicate apoptosis and pyroptosis"，随后用转录组里"BCL2, Bax, Caspase3, Caspase7, c-Myc, LATS1, Mcl1, and YAP1 change slightly"来排除凋亡。这句"change slightly"没有任何统计量，属于叙述性排除，而且它依赖一套未公开的差异阈值。按现行共识，判定焦亡至少需要 caspase-1 的活化证据、GSDMD 的 N 端片段、以及 IL-1β/IL-18 的成熟与释放；本文只给出总 GSDMD 与总 caspase-1 的条带，抗体是否识别活性片段未交代，也没有 LDH 释放、PI 染色或 ELISA。于是"pyroptosis"在这篇文章里是由表达谱推出的标签，并非被直接测到的过程。这一点直接决定了标题用词的分量：标题写的是"promoting microglial pyroptosis"，而实测到的只是焦亡相关蛋白升高。

### 单臂干预、单一剂量：方向可信，幅度不可信

AAV 只给了一个剂量（1.5 × 1011 v.g./mouse），TuD 只给了一个时间窗，既无剂量-反应，也没有"抑制到几成对应缓解几成"的关系。Fig. 2C 的体重与 Fig. 2D 的 NSS 都是相对某对照"改善"，但对照组自身的病程基线没有被刻画：感染后第几天最重、死亡率多少、NSS 的分布如何，正文都没有交代。缺少病程基线，"alleviated"就失去参照系——读者无法知道这是把 5 分降到 4 分，还是把 2 分降到 1 分。同理，rAAV2/PHP.eB 经尾静脉递送，脑内转导效率仅以"GFP indicates the area infected by the AAV"的荧光图呈现，没有阳性细胞百分比，无法判断未受累脑区是否充当了"阴性"的假象来源。

### 可溶性抗原是一个未定性的刺激物，"体外模拟感染"缺一座桥

BV2 实验用"stage IV"虫体的可溶性抗原，浓度 1.25、2.5、5 μg/mL。正文没有说明抗原制备、总蛋白定量方式、内毒素水平，也没有内毒素对照或已知 TLR 配体的阳性对照。在 5 μg/mL 粗提物刺激下看到 NLRP3 与 IL-1β 升高，与"虫源性抗原特异性激活 CEBPα/miR-101b-3p 轴"之间还隔着"是否为内毒素污染所致"这一必须排除的替代解释。Fig. 5B 的浓度梯度只能说明刺激强度与读数同向，不能说明刺激物的身份，更不能说明该轴是特异性通路。

### 结论段与摘要用了两把不同的尺子

摘要写"we found that CCAAT/enhancer-binding protein alpha (CEBPα) directly bound to the − 6-k to − 3.5-k region"，结论写"may be potential therapeutic targets"。前者是超出方法能力的断言（见第一遍关于报告基因的讨论），后者是恰当的可能性表述；两种措辞并列在同一篇文章里，说明各段缺乏统一的证据标尺。讨论用"novel CEBPα/miR-101b-3p/pyroptosis pathway"概括整条轴，但这条轴的关键一环——miR-101b-3p 在宿主细胞内的靶基因——在本文中完全空缺：作者只在前作里说它靶向虫体 SOD3，本文没有任何实验把 miR-101b-3p 与 NLRP3 通路连起来。所谓"通路"的中间段，是靠时间先后与共变补齐的。

### 抗体特异性没有验证，整条"焦亡"结论压在五支抗体上

NLRP3、caspase-1、GSDMD、IL-1β、IL-18 五种蛋白的变化构成了"焦亡"的全部实测内容，但正文没有给出任何一支抗体的验证信息：既没有用敲低或敲除样本证明条带位置正确，也没有说明 GSDMD 抗体识别的是全长（约 53 kDa）还是 N 端活性片段（约 31 kDa），更没说 caspase-1 抗体识别的是酶原还是剪切后的 p20。这一点在焦亡研究里是硬性要求：全长 GSDMD 升高只说明表达上调，只有 N 端片段出现才能说明成孔活性被激活。本文图注用"pyroptosis proteins (Caspase1, NLRP3, GSDMD, IL-1β, and IL-18)"这样的统称，把"表达升高"与"通路激活"两件事合并成一个词，抗体层面的不确定性因此被完全遮住。

### 亚组与交互缺席，不同时相与不同脑区被平均掉

广州管圆线虫在非允许性宿主脑内的病程有明显时相：幼虫移行、死亡降解、嗜酸性浸润、肉芽肿形成依次发生，14 dpi 与 21 dpi 的病理性质并不相同。本文的 Western blot 只取了这两个时间点（"significantly up-regulated 14 days post-infection and 21 days post-infection"），NSS 与体重曲线的时间点未在正文列出，病理切片（Fig. 3A–3C）也没有标注取材天数。于是"感染后炎症加重"被压成一个没有时间结构的总效应。同样被压掉的是空间信息：虫体周围、软膜下、脑实质深处是三类不同的炎症微环境，Fig. 2E 与 Fig. 3A 都只给出"炎症浸润减轻"的总体判断，没有按区域分层。对一篇要在机制层面立论的文章，缺少时相与区域的分层意味着"CEBPα 在哪一阶段起作用"无法回答。

### 无法核实（需补充材料）

感染后各时间点的死亡率与 NSS 分布；AAV 空载组与 scramble TuD 组的完整对照数据；可溶性抗原的内毒素检测；miR-101b-3p 在小胶质细胞内的下游靶点（无 3'UTR 报告基因、无靶点验证）；CEBPα 体内功能缺失实验；TUNEL 阳性细胞与 Iba1 的双标比例；TuD 对其他 miRNA 的非特异抑制。这些缺口决定了"通路"能否被称作通路。

DeepSeek
