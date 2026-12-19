# miR-132/212 经靶向多巴胺转运体负向调节阿片类奖赏（*Translational Psychiatry*，2026）
证据基础：全文（*Translational Psychiatry*，2026；DOI: 10.1038/s41398-026-03915-9）

## 第一遍：研究方法与统计

### 核心行为实验的实际 P 值与图注相反

Fig. 5B 是"VTA 过表达 miR-132 降低雄性大鼠吗啡 CPP"的主实验。正文写 "there was a reduction in the CPP score of the miR-132-OE group in male rats (F (1, 60) = 2.90, P = 0.09, Fig. 5B)"，P = 0.09；而同一张图的图注写 "The miR-132 OE group displayed a significantly lower CPP score compared with the control group after the AAV injected into the VTA (n = 16)"。摘要据此写 "overexpression of miR-132 attenuated morphine preference in male and female adult rats, as well as adolescents"。一处是 0.09，一处是 "significantly"，二者不可能同时成立。这是全文最关键的一个数字，因为它决定了"过表达减轻奖赏"这一方向是否在雄性成年鼠中成立；雌性与青春期组的结果（Fig. 5I、5J）无法替代雄性主实验。

### 自由度与样本量对不上

Fig. 1B 报 F (1, 32) = 49.58，图注写 n = 9；两臂各 9 只、共 18 只时，一元方差分析的误差自由度应是 16。Fig. 5B 报 F (1, 60)，n = 16；两臂 32 只，误差自由度应是 30。Fig. 4C、4D 报 F (1, 34)、F (1, 32)，n 亦为 9。统计节明确写 "One-way analysis of variance was performed"，而 (1, 60)、(1, 34) 这类自由度只能来自含时间或重复测量的双因素设计。三种可能：实际用了重复测量方差分析而未说明；n 的含义与图注不同（按每只动物的多次测试计）；或自由度抄错。无论哪一种，读者无法据此复算任何一条结论。

### 分子实验的 t 值提示技术重复被当成生物学重复

Fig. 1C 报 t = 11.26 与 10.70，Fig. 1E 报 t = 28.77 与 16.19，n 均为 3。以每组 3 个样本、自由度 4 计算，t = 28.77 意味着组内变异只有组间差的百分之一量级，这在动物组织的 qPCR 中极罕见，更接近同一份 cDNA 的多次加样。统计节写 "at least three independent experiments performed in duplicate"，Fig. 2 图注却写 "performed in triplicate"；两种说法并存，说明"独立实验"与"技术平行"在全文没有区分。n = 3 的动物组织样本，还意味着每组只有三只鼠，而行为部分用的是 9 至 16 只。

### 组织取材时间在两处不同

Results 写 CPP 测试后 "Twenty-four hours after CPP test, we remove their brains for detection"；Methods 的 Tissue sample preparation 写 "The rats were decapitated without anesthesia 2 h after the end of the 15 min CPP test"。24 小时与 2 小时对应完全不同的分子状态：前者是记忆巩固后的稳定改变，后者更接近测试时的急性反应。miRNA 与 DAT 的半衰期不足以让两个时点等价，而全文的"慢性吗啡降低 miR、升高 DAT"正建立在这个时点上。

### 雌性与青春期组只有一半的设计

Fig. 5I、5J 只做了 miR-132 过表达，没有对应的 sponge 组，也没有测 DAT；雌鼠未报告动情周期分期，青春期鼠的日龄或周龄在 Methods 中完全没有定义（Animals 一节只写成年 SD 大鼠 260–280 g）。这使得"跨性别、跨年龄一致"实际是"一种操纵在两个额外组中各做了一次行为测试"，而 DAT 这一中介变量在这些组里没有被测量。

### 微透析与药理学对照的强度

Fig. 3H–J 的微透析 n = 3，探针体外回收率约 14%，只报了两条 t 值（NAc t = 6.00，VTA t = 4.46），没有给出基线、时间过程或按回收率校正后的绝对浓度。体外部分用 desipramine 排除 NET、用 nomifensine 排除 DAT，逻辑清楚；但体内只用了 GBR12909 单点剂量（1 μg/0.5 μl/side），没有剂量梯度，也没有在体 nomifensine 对照来确认效应确实经 DAT。

### 图注与结果段的数值归属混乱

Fig. 5C 一个面板里并列了三个 t 值（miR-132 升高 t = 5.20、DAT mRNA 下降 t = 6.87、DAT 蛋白下降 t = 2.75），读者无法确定它们对应哪三张小图。Fig. 1 的 D 与 F、G 与 H 在图注中被合并描述（"D, F DAT expression…"），正文却逐个引用。统计节还写 "the post hoc analyses are indicated by asterisks in the figures but are not described in the results section"，等于声明事后比较不做文字交代；对 Fig. 2A–D 这类三组比较（对照、mimic、inhibitor），读者只能从星号猜哪两组之间显著。

### 基线偏好与计分口径没有报

CPP 用的是无偏、平衡的条件化程序，这一点设计上是对的；但基线偏好测试的结果从未报告。若两组在条件化前的初始偏好就有差异，基准化（用测试值减基线值，或把基线作为协变量）是必须的，文中既未给基线，也未说明是否做了校正。计分口径同样不统一：Methods 把 CPP score 定义为"吗啡侧停留时间减盐水侧停留时间"，Fig. 1B 报的却是"time spent in the morphine-paired chamber"，两者在数值上不可互换，而雄性、雌性与青春期三组的主结果分别用哪一种口径呈现，图注没有交代。

DeepSeek
