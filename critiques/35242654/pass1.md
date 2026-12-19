# 超声联合无创产前检测在产前筛查中的应用（*Translational Pediatrics*，2022）
证据基础：全文（*Translational Pediatrics*，2022；DOI: 10.21037/tp-21-617，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 表 1 低危列的 1,634 例与「346 例接受羊膜腔穿刺」不能同时成立

`## Patients` 写「The data from 3,050 pregnant women who underwent NIPT were collected」，`## Chromosomal abnormalities detected by NIPT` 写「were 2,954 pregnant women in the NIPT low-risk group and 96 pregnant women in the NIPT high-risk group」，随后「346 out of 3,050 pregnant women indicated for amniocentesis underwent prenatal diagnosis」。既然 96 例高危全部做了产前诊断，低危一侧做过核型的上限就是 346 减 96，即 250 例。

表 1 的低危列（L）却给出：T21 阳性 3、阴性 318；T18 阳性 0、阴性 340；T13 阳性 0、阴性 342；其他常染色体阳性 0、阴性 323；SCA 阳性 6、阴性 302。五列相加为 1,634，其中阴性 1,625 例。也就是说，表 1 声称有 1,625 名 NIPT 低危孕妇拿到了核型结果，而正文说接受穿刺的总共只有 346 人。这不可能是排版错位：1,625 是 250 的 6.5 倍，且这五个阴性数字在表 3 里被逐一用作了分母的组成部分（318、340、342、323、302 分别出现在 T21、T18、T13、其他常染色体与 SCA 的特异度分子上）。一个数字被两处使用，说明它不是笔误，而是整张效能表的基础。

更麻烦的是，低危组的 2,954 例里若真有 1,634 例做了核型，那 9 例假阴性（3 例 T21、6 例 SCA）的发现方式就必须交代——是穿刺发现的，还是产后随访发现的？`## Research methods` 只写「Postnatal follow-up was performed for the mothers with low-risk NIPT results」，没有给出随访中发现染色体异常的路径。这个环节决定了后文所有敏感度估计的性质。

### 表 3 的 96.95% 特异度与表 2 的 72%–85% 不可能来自同一批 344 例

表 3 的 T21 特异度写作 96.95%（318/328），T18 为 98.84%（340/344），T13 为 98.84%（342/346），其他常染色体为 93.35%（323/346），SCA 为 91.24%（302/331）。分母 328 与 344 的差值是 16，而 T21 的真阳性是 18、T18 是 2，说明分母的构造方式是「346 减去该病的真阳性数」。这样一来，阴性侧只能来自那 344 至 346 例做过核型的人，而 T21 的阴性数 318 已经超过低危可做核型的 250 例上限，缺口 68 例。

表 2 给出的分层结果与此方向相反。高龄组的特异度是 72.09%（31/43），非高龄组 78.20%（208/266），血清学临界/高危组 85.71%（12/14），血清学低危组 77.78%（7/9），有软指标组 84.89%（118/139），无软指标组 73.62%（120/163）。六个数落在 72% 到 86% 之间，没有任何一层接近 96.95%。若 318 名阴性孕妇真的分布在上述各层里，合并后的特异度不可能比每一层都高出十个百分点以上；反过来，若表 2 的分层是对的，表 3 的特异度就必须下调到七成多。

还有一处结构性问题：表 2 的六列不是互斥分层，而是互相重叠的子集。六列的 PPV 分母相加为 193（22、74、4、3、32、58），而全组 NIPT 高危只有 96 例；仅高龄与非高龄两列（22 与 74）就已经把 96 例用完了。这意味着表 2 每一列的敏感度与特异度都建立在同一批人身上被反复切分，列与列之间不能相互比较，作者却在 `## Chromosomal abnormalities detected by NIPT` 里据此写「the screening efficacy of NIPT was comparable between the advanced age group and the non-advanced age group, indicating that NIPT is applicable to all age groups」。

### 阳性病例的合计数出现三个版本：35、26、28

同一小节内，「karyotypic abnormalities were detected prenatally in 35 cases, including 15 cases of T21, 2 cases of T18, and 9 cases of SCAs」这句话里，15 加 2 加 9 等于 26，与句首的 35 差 9 例；表 1 高危列的阳性合计同样是 15 加 2 加 0 加 0 加 9，等于 26。

到了 `## Relationships between ultrasound soft markers and fetal chromosomal abnormalities` 又出现第三个数：「Karyotypic abnormalities were confirmed by amniocentesis in 28 fetuses, including 18 cases of T21, 2 cases of T18, 8 cases of 47,XXY, 4 cases of 47,XYY, and 3 cases of 45,X/46,XN mosaicism」。这里列出的五项相加是 35（18+2+8+4+3），句首却写 28。把表 7 逐行相加得到的结果也是 35：T21 高危 15 行加低危 3 行共 18 例，T18 两行各 1 例共 2 例，47,XXY 六例加低危两例共 8 例，47,XYY 四例，45,X/46,XX 一例与 45,X/46,XY 两例合计 3 例。

于是同一批 3,050 人的染色体异常总数在正文里是 35、26、28 三个值。其中 26 是「高危组内的阳性数」，35 是「含低危组 9 例假阴性的全部阳性数」，28 则是无论如何都对不上的数。这三个数分别支撑不同的结论：用 26 算，高危组 PPV 是 27.1%；用 35 算，全队列阳性率是 1.15%。作者在摘要里报的是「overall positive rate of fetal T13, T18, and T21 was 0.66%」，这个 0.66% 对应 20 例（15 加 3 的 T21 与 2 例 T18），只覆盖三个目标染色体，与上面三个总数又不同源。

### 卫生经济学的两条臂筛的不是同一组疾病，ICER 口径也不一致

表 8 写明「Sensitivity of serological screening 54.5%」「False positive rate of serological screening 10%」，并在正文注明这项敏感度只针对 T21 与 T18（「the sensitivity and the FPR of serological screening for chromosome aneuploidy (including T21 and T18)」）。按表 8 的发病率（T21 0.15%、T18 0.025%、T13 0.05%）折算到 100,000 人，T21 加 T18 共 175 例，乘以血清学接受率 67% 与敏感度 54.5%，得 175×0.67×0.545 ≈ 63.9，与结果中的「serological screening prevented the delivery of 63.90 fetuses」完全吻合。

NIPT 一条臂用的却是三个病：225 例（含 T13 的 50 例）乘以接受率 70% 与敏感度 85%，得 225×0.70×0.85 ≈ 133.9，与「NIPT prevented 133.88 births」吻合。也就是说，两条臂的「避免出生数」分别以 175 例与 225 例为基数，一条筛两个病、一条筛三个病，然后被直接放在一起比较并据此得出 NIPT 更优。分母不同，比较不成立。

成本一侧的口径更明显。结果的 NIPT 侧只算「a total cost of 186,669,451 RMB」，ICER 为 1,394,304（186,669,451 除以 133.88 确为 1,394,304）；血清学一侧则把社会成本并入：「the additional social cost of serological screening was calculated to be 58,825,188 RMB」，(38,631,043.5 加 58,825,188) 除以 63.90 约为 1,525,137，与表 9 一致。表 9 的「Social costs」一行，血清学是 58,825,188，NIPT 是一个破折号。同一张表里一边计社会成本、一边不计，得到的两个 ICER 便不可比。

`## Discussion` 自己也承认了另一套数：「the cost of NIPT in avoiding the births of infants with chromosomal aneuploidies was 1,394,356.31 RMB, while the cost of serological screening was 604,554.67 RMB」。38,631,043.5 除以 63.90 确实是 604,554.7，这说明讨论部分用的是不含社会成本的口径。同一个量在结果与讨论里相差 2.5 倍（1,525,137 对 604,554.67），而按后一对数字，血清学每避免一例的成本只有 NIPT 的四成三，结论方向与摘要相反。文中还出现「serologic screening caused the birth of 69.98 infants with chromosomal aneuploidies」，这个 69.98 在表 8 的任何参数下都算不出来（175 减 63.90 等于 111.1），却正是社会成本 58,825,188 的被乘数（58,825,188 除以 69.98 等于 840,600，即家庭视角 390,600 与社会视角 450,000 之和）。

### 「软指标越多风险越高」没有检验，也没有无软指标的基线

`## Relationships between ultrasound soft markers and fetal chromosomal abnormalities` 给出三个率：单个软指标 7.55%（8/106）、两个 12.50%（5/40）、三个及以上 16.67%（1/6），并据此写「the risk of fetal karyotype abnormalities increases with the increased number of ultrasound soft markers」。这三个率之间没有任何检验：没有趋势检验，没有卡方，没有给出 OR 或 RR，也没有置信区间。1/6 这个格子意味着三个及以上组只有 6 人，任何区间都会横跨 0 到 40% 以上。

更关键的是缺少基线。336 例做了超声的人中，184 例「没有超声软指标」，这一组的核型异常率全文没有给出，因此「有软指标风险更高」缺少对照。表 5 只列了有软指标的人，表 6 只列了已确诊异常的人，两者都无法还原无软指标组的异常数。没有这个分母，7.55% 与 12.50% 只是两个孤立的百分比，读者无法判断软指标本身是否带来额外风险，也无法判断它与母龄这一更强的风险因素如何分配效应。全文没有做过任何多因素模型（logistic 回归或年龄分层后的 Mantel–Haenszel），而 `## Discussion` 明确写「The risk of abnormal fetal chromosomal variations increases with maternal age」，两个风险因素在同一批人身上从未被分开估计。

### 无法核实（需补充材料）

表 1 低危列 1,625 例阴性核型从何而来；346 例穿刺者中低危 250 例的指征分布；9 例低危假阴性（3 例 T21、6 例 SCA）的发现途径与时点；NIPT 检测失败（no-call）的例数与处理；2,954 例低危中未随访的 1,141 例的结局；核型分析的分辨率与是否做 CNV；超声由几位医师完成、软指标的判读一致性；卫生经济学模型中 69.98 例的计算过程；社会成本为何只记在血清学一侧；表 2 六列的重叠关系与合并方式。以上均无法从正文核实。

DeepSeek
