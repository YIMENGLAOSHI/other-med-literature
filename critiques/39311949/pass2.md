# 基于增强 CT 影像组学预测食管鳞癌神经周围侵犯（*Abdominal Radiology*，2025）
证据基础：全文（*Abdominal Radiology*，2025；DOI: 10.1007/s00261-024-04562-8，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「首次」这句自我定位被同一篇讨论推翻

`## Discussion` 的第一句是「To the best of our knowledge, this study represents the pioneering attempt to explore radiomics features extracted from CECT images as noninvasive indicators for predicting PNI in ESCC.」而在同一节的稍后，作者自己写「Currently, only one study has utilized CT-based radiomics to PNI in ESCC. Zhou et al. reported that a contrast-enhanced CT-based radiomics model noninvasively predicted the preoperative PNI status of ESCC patients, with an AUC of 0.80 in the training cohort, and 0.73 in the test cohort. In addition, nomograms combining radiomics features with clinical features showed superior predictive performance, with AUC values of 0.83 for the internal validation cohort and 0.80 for the external validation cohort.」

这两句不能同时为真。前一句说此前没有人做过，后一句不仅指出有人做过，而且给出了完整的性能数据。更麻烦的是，被引的那项研究还做了本文没有做的两件事：把影像组学特征与临床特征合并成列线图，以及做了外部验证。也就是说，本文在创新性上不成立，在方法完整性上也不占优。摘要与方法里所有「novel approach」「a new direction」的说法，都建立在这个被自己推翻的前提上。

同一段还写「Our results showed that the RF-radiomics model using the whole-tumor volume obtained comparable AUC values to the previous study」。0.767 对 0.73 确实接近，但「comparable」这个词掩盖了一个结构性差别：对方的 0.73 来自外部或独立测试，并配有 0.80 的外部验证列线图；本文的 0.767 来自一个可能被特征筛选污染的内部 7:3 划分。两者不在同一证据层级上，不能并列。

### 训练集与测试集的 AUC 只差 0.006，这个稳定本身值得怀疑

表 2 中 RF 的训练集 AUC 为 0.773（0.716–0.830），测试集为 0.767（0.678–0.856）。在影像组学文献里，内部 7:3 划分后测试集 AUC 通常比训练集低 0.03 至 0.10，因为 1595 个特征在高维空间中极易过拟合。本文几乎不衰减，有几种解释：特征筛选确实做得干净、样本量足够大（279 例训练）、或者筛选过程中测试集的信息已经渗入。

从数据形态看，第三种解释有间接支持。同一组 6 个特征，LR 的 AUC 只有 0.627（训练）与 0.638（测试），几乎等于随机；SVM 为 0.712 与 0.683；RF 跳到 0.773 与 0.767。若这 6 个特征与 PNI 之间存在稳定的、可用线性边界刻画的关联，逻辑回归不会如此接近 0.5。LR 的失效意味着信号是高度非线性的，而非线性模型更容易拟合噪声。RF 在两个集合上都保持较高 AUC，既可能说明它捕捉到了真实的交互结构，也可能说明训练集与测试集共享了筛选阶段引入的偏倚。要区分这两种可能，需要嵌套交叉验证或重复划分，本文没有做。

### 模型可能只是在预测 T 分期，而这一点从未被检验

表 1 显示 PNI 与病理 T 分期的关联极强：训练集 PNI 阳性者 89.7% 为 pT3–4，阴性者 59.4%（P < 0.001）；测试集为 91.9% 对 72.0%（P = 0.028）。PNI 与浸润深度本来就是同一生物学过程的不同侧面，深部浸润的肿瘤更容易累及神经。这意味着一个能预测 PNI 的影像组学模型，很可能只是在预测「肿瘤已经穿透食管外膜」。

问题在于作者没有做任何区分性分析。要证明影像组学带来了 T 分期之外的信息，至少需要：在 pT3–4 亚组内单独评估模型的判别力；或者构建一个「影像组学 + 临床/影像分期」的联合模型，报告相对单一分期的增量（ΔAUC、NRI、IDI）。全文既没有联合模型，也没有分层分析，甚至连常规 CT 的 cT 分期都没有提取——`## Limitations` 自己承认「this study could have comprehensively evaluated routine CT features, such as thickness, length, volume, tumor morphology, CT attenuation values, and enhancement characteristics」。在这句话成立的前提下，「影像组学可以无创预测 PNI」这一结论与「影像组学可以预测局部进展」之间没有可分辨的差别。

### 阳性预测值刚过一半，支持不了「指导治疗决策」的措辞

在 31% 的 PNI 患病率下，测试集 RF 的敏感度 0.676、特异度 0.744、PPV 0.543、NPV 0.836。换算成具体人数：100 例患者中约 31 例真阳性，模型会标出约 39 例阳性，其中 21 例为真阳性、18 例为假阳性。也就是说，被判为「高危」的患者里将近一半并没有神经周围侵犯。在「高危者考虑辅助治疗」的决策场景里，这个假阳性比例意味着近半数患者会被过度治疗；而在「低危者免于辅助治疗」的场景里，NPV 0.836 意味着约 16% 的阴性者被漏掉。

摘要与讨论的措辞比这个数字所能支撑的强得多：「can noninvasively predict the PNI in ESCC preoperatively」「This novel approach could enhance patient management」「radiomics analysis should be used to guide treatment planning」。should be used 是规范性判断，而支撑它的是一个 PPV 0.543 的模型。讨论引用 Sun 等人的观点「PNI-positive, lymph-node-negative ESCC patients may benefit more from adjuvant therapies」，把临床决策的分量加在模型上，却没有讨论在 PPV 0.543 的条件下，把模型用于筛选会导致多少人被错误地归入辅助治疗组。

DCA 的结论也需要打折。`## Discussion` 写「DCA further demonstrated that the RF-based radiomics model provided a higher overall net benefit than the other two radiomics models」，比较对象只是 LR 与 SVM，而不是「现有临床路径」或「按 pT 分期决策」。一个模型在三条曲线中净收益最高，不等于它比现行做法更有价值。

### 两台机器、两种重建、一个期相，外推的边界比文中承认的更窄

`## CT imaging and segmentation` 交代了两台扫描仪的全部参数差异：管电压相同（120 kVp），但螺距 1.2 对 0.992:1、重建算法 b20-40f 对 standard、重建层厚 1 至 2 mm 对 1.25 mm。作者用重采样到 1 × 1 × 1 mm 与灰度带宽 25 来做预处理，但这两步只能统一几何与灰度离散化，无法消除不同厂商重建核带来的噪声纹理差异——而这正是影像组学特征最敏感的部分。

文中没有报告 scanner 在 PNI 阳性与阴性组之间的分布，没有把 scanner 作为协变量，也没有做 ComBat 或其他批次校正。若 scanner 2 的病例在时间上更晚、PNI 阳性率更高（例如随病理取材与判读规范改进而上升），那么模型学到的可能是「哪台机器拍的」，而不是「肿瘤是否侵犯神经」。这一点是内部效度的硬伤，且无法从现有表格中排除。

外推还有两层限制。第一，只用了动脉期，没有门静脉期；不同期相对肿瘤异质性的表达不同，作者没有说明为何选动脉期，也没有做双期比较。第二，`## Discussion` 提到「For ESCC patients who undergo neoadjuvant therapy followed by esophagectomy」，但 `## Patients` 与病理分期（pT、pN、pTNM，而非 ypT、ypN）都没有说明这批患者是否接受过新辅助治疗。若混入了新辅助后的病例，治疗相关的纤维化与坏死会改变纹理，也会改变 PNI 的判读；若全部为直接手术，那么结论不能外推到目前越来越普遍的新辅助人群。

### 这篇证据实际能支撑的三句话

把上面几条收拢，本文能支撑的是：第一，在单中心 398 例接受切除的食管鳞癌患者中，基于动脉期增强 CT 提取的 1595 个影像组学特征经四步筛选后保留 6 个，随机森林模型在内部 7:3 划分的测试集（n = 119，阳性 37 例）中取得 AUC 0.767（95% CI 0.678–0.856）、敏感度 0.676、特异度 0.744；第二，在同一批特征上，逻辑回归的判别力接近随机（AUC 0.627 与 0.638），提示信号以非线性为主；第三，模型判别力优于逻辑回归（DeLong 检验训练集 P < 0.001、测试集 P = 0.007），与 SVM 的差异不显著（0.642 与 0.147）。不能支撑的是：这是该问题的首次研究、模型可用于指导治疗决策、模型优于既有影像组学工作、结论可外推到其他中心或其他扫描设备。

还有一处需要点出的报告问题：`## Main points` 写「This large retrospective study demonstrated that CECT-based radiomics analysis, particularly utilizing the RF, can noninvasively predict the PNI in ESCC preoperatively」。398 例在影像组学里属于中等规模，不是 large；而「demonstrated」对应的是一个未经外部验证的内部划分结果。这句概括与正文的证据强度不匹配。

### 无法核实（需补充材料）

特征筛选是否使用全部 398 例；三个模型的超参数与调参数据来源；是否做过嵌套交叉验证或重复划分；scanner 与 PNI 状态的关系及是否做过批次校正；动脉期采集的触发方式（团注追踪还是固定延迟）；是否纳入新辅助治疗后的病例；PNI 判读的免疫组化辅助与两位病理医师的一致性；pT3–4 亚组内的模型表现；影像组学 + cT 分期的联合模型与增量指标；DCA 中与临床路径的比较；模型阈值的确定方式。以上决定 AUC 0.767 是否可信、是否具有独立价值，正文均未提供。

DeepSeek
