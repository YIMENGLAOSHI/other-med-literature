# 扩散张量成像用于勾画胶质母细胞瘤放疗靶区边界的探索（*Journal of Medical Imaging and Radiation Oncology*，2025）
证据基础：全文（*Journal of Medical Imaging and Radiation Oncology*，2025；DOI: 10.1111/1754-9485.13873，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 复发模式分析是被照射野定义出来的，不能反过来验证照射野

`## Determination of Tumour Recurrence and Definition of Recurrence Pattern` 写明：「The target volumes for all patients were delineated in accordance with the RTOG standards」，复发的判定则按复发灶落入 95% 处方剂量（60 Gy）等剂量线内的体积比例分层：超过 80% 为野内，20%–80% 为边缘，低于 20% 为远隔。结果是 33 例复发中 23 例（69.7%）野内、7 例（21.21%）边缘、3 例（9.09%）远隔。

这个分布不能用来评价「2 cm 外扩是否足够」。所有患者都按同一套标准照射，照射野本身就覆盖了手术腔外 2 cm 左右的组织；复发灶落在野内，首先说明的是「它落在被照射的区域里」，而不是「肿瘤浸润没有超过 2 cm」。要判断外扩是否足够，需要的是「复发灶相对于实际 CTV 边界的距离分布」，即每一例的复发灶中心与 CTV 边缘的几何距离；本文给的是与 95% 等剂量线的关系，两者在等剂量线外扩不均匀时会给出不同答案。

作者自己已经意识到这一点：`## Discussion` 写「over 90% of recurrences were either local or marginal, suggesting that the majority of recurrences occurred within the previously irradiated region. This finding indicates limited value in refining the target boundary」。这句判断与摘要的「represents a promising avenue that holds potential to enhance precision and accuracy」直接冲突。同一批数据，讨论里读成「精细勾画的价值有限」，摘要里读成「有前景」。

### 全文没有写出这 41 例实际用的 CTV 外扩是多少厘米

这是本文最关键的一处空缺。整篇文章的问题是「2 cm 够不够、要不要 3 cm」，而研究对象自己接受的 CTV 外扩数值从未出现。`## General Information` 只写「in accordance with the RTOG standards」，剂量写的是 60 Gy/30 次，没有写 GTV 到 CTV 的外扩距离、也没有写是否采用两阶段缩野。

缺了这三个数字，读者无法回答一个基本问题：这 41 例的复发之所以 90% 落在野内，是因为外扩 2 cm 已经足够，还是因为外扩 2.5 cm 把所有浸润都包了进去？如果实际用的是 2.5 至 3 cm，那么本文测到的「3 cm 处 DTI 才回到正常」恰好与该外扩一致，结论应当是「现行外扩合理」；如果实际用的是 1.5 cm，结论才可能是「需要扩大」。同一个复发分布，在两种外扩下支持相反的结论。

### 「3 cm 处不显著」被当成了「3 cm 处正常」，再被当成了「浸润可达 3 cm」

`## Discussion` 的推理链是：ADC 与 FA 在 2 cm 处仍与正常组织不同，在 3 cm 处「converge towards similarity with normal tissue」，因此「GBM infiltrates an area extending no less than 2 cm beyond its visible boundaries; therefore, radiation therapy target expansion for GBM patients should be no less than 2 cm」，并在摘要写「could be > 2 cm and sometimes up to 3 cm」。

这条链上每一步都在扩大结论。第一步，「不显著」只说明在当前样本量下无法排除零假设，不说明差异为零；文中没有给出等效性界值，也没有给出 3 cm 处差值的置信区间。第二步，「浸润可达 3 cm」需要的是在 3 cm 处仍能检出异常的证据（例如 3 cm 处 rADC 显著大于 1），而不是在 3 cm 处检不出。第三步，「应当不小于 2 cm」是一个临床建议，它需要剂量-效应或复发-生存数据支持；本文既没有比较不同外扩下的结局，也没有报告任何生存分析。

同一段还写「Currently recommended guidelines by NCCN as well as European guidelines propose target volume expansions smaller than 2 cm based on certain literature. However, considering our study results, caution should still be exercised regarding this practice」。以一项 41 例、无结局数据、核心指标无具体数值的回顾性研究，去质疑现行指南的外扩范围，证据强度与主张强度不匹配。

### 没有任何病理金标准，DTI 信号改变无法归因于肿瘤浸润

全文把 ADC 升高与 FA 降低解释为「tumour infiltration」（「These results indicate that patients with subtotal resection have more tumour infiltration in the corresponding location」），但 41 例中没有一例做过影像-病理对照：没有立体定向活检，没有术后标本的坐标配准，也没有复发后的病理确认（复发判定依赖 RANO 与 MDT 讨论，`## Determination of Tumour Recurrence and Definition of Recurrence Pattern` 未提及组织学确认）。

ADC 升高的原因在这类患者里至少有五种：肿瘤细胞密度下降（坏死）、血管源性水肿、术后囊变、放疗后脱髓鞘、脑脊液 partial volume。FA 降低的原因同样多：纤维束破坏、水肿推移、手术切断、交叉纤维。作者在 ROI 选择时排除了「evident cystic tissues, haemorrhage, necrosis, calcification」，但排除的是「明显的」，显微层面的水肿与浸润无法凭常规 MRI 区分——这正是文章在引言里批评常规 MRI 的理由（「imprecise lesion identification and the challenge of differentiating between vasogenic and tumour-related edema」），而 DTI 的 ADC 本身同样无法区分这两者。

对照侧的选择也有问题。方法写「A control reference point of equal size was selected from corresponding normal brain tissue on the contralateral side」，若对侧无法取（例如腔体跨越中线）则取同侧。胶质母细胞瘤的血管源性水肿可以越过中线，对侧「正常」组织未必正常；同侧对照则更可能落在水肿区内。文中没有报告有多少例用了同侧对照。

### 次全切组需要更大外扩的建议，缺了最关键的一步比较

摘要的结论之一是「We recommend appropriately larger expansion of the target volume for patients with subtotal tumour resection」。这一建议的依据是 STR 组在腔边缘与 2 cm 处的 ADC 更高、在 1 与 2 cm 处的 FA 更低。

但文章没有做一项能把这条建议落地比较：STR 组与 GTR 组的复发模式分布。`## Recurrence Analysis` 按分子分型（MGMT、TERT）与 Ki-67 分层报告了边缘复发的比例，唯独没有按切除程度分层。若 STR 组的边缘复发比例确实更高，建议才有直接支撑；若两组相近（考虑 STR 组本身残留更多，野内复发的比例可能更高），那么「更大外扩」就不是从复发数据推出来的，而是从影像参数推出来的，中间隔着一整段未验证的假设。

同样缺的还有 STR 组的实际残留体积。表 1 只给了 STR 17 例（41.5%）这一个数字，没有残留体积、没有残留位置（是否邻近脑室、是否邻近功能区）。而「腔边缘外 2 cm」这一采样位置，在残留体积大的患者身上可能仍落在肿瘤内，在残留体积小的患者身上可能已在水肿区，两者的 ADC 差异会被混在一起。

### 分子亚型的结论与自己的统计结果相反，Ki-67 的结果被略过

`## Discussion` 先写「there is no statistically significant difference between different molecular subtypes and high/low Ki‐67 index groups」，随后写「Nevertheless, patients with MGMT promoter non‐methylation combined with TERT promoter mutations, as well as those with MGMT promoter non‐methylation alone, demonstrate higher rADC ratios and lower rFA ratios across various ranges outside the surgical cavity. This suggests that tumours of these molecular subtypes have a greater extent of infiltration, necessitating a wider expansion of the radiation target area」，并自己承认「the discrepancy with the findings of the current study」。

一段话里同时出现「无显著差异」「仍然提示浸润更广」「需要更大外扩」「与本研究结果不符」四种表述。它们的组合方式是：以不显著的总体检验为前提，用两个边缘显著的亚组比较（p = 0.027 与 p = 0.023）支撑一个临床建议，再承认这与自己的数据不符。这类写法会让只读讨论的读者以为亚组差异是被证实的。

Ki-67 的结果则被完全略过：`## Variation Trends of DTI Parameters at Different Distances From the Surgical Cavity in Relation to Different Ki‐67 Indices` 报告 ADC 与 rADC 呈先升后降、FA 与 rFA 呈渐升但组间无差异，讨论里只用「high/low Ki-67 index groups」一句带过，没有讨论为什么增殖指数最高的那一半患者没有表现出更广的浸润。

### 无法核实（需补充材料）

41 例实际使用的 GTV→CTV 外扩距离与缩野方案；每例的残留体积与位置；STR 与 GTR 两组的复发模式分布；复发灶到 CTV 边界的几何距离；是否有任何病例做过影像-病理对照；复发是否经组织学确认；假性进展的比例与判定方式；对侧对照不可用而改用同侧对照的例数；MRI 距手术的时间；ADC 与 FA 在 3 cm 处的具体差值与置信区间；生存数据。以上均无法从正文核实。

DeepSeek
