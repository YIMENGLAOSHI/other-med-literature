# 基于增强 CT 影像组学预测食管鳞癌神经周围侵犯（*Abdominal Radiology*，2025）
证据基础：全文（*Abdominal Radiology*，2025；DOI: 10.1007/s00261-024-04562-8，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 数据可得性声明与本文实际做的事完全相反

`## Data availability` 只有一句：「No datasets were generated or analysed during the current study.」这是一句适用于综述、评论或方法学述评的模板话，出现在一篇分析了 398 例患者的增强 CT、抽取了 1595 个影像组学特征、训练了三个分类器并做了校准与决策曲线分析的论文里，与其内容直接冲突。本研究不仅分析了数据集，而且分析的是一个由影像、病理与临床变量构成的多模态数据集。声明与实际不符，后果是实质性的：读者无法据此获得 DICOM 影像、分割掩膜（ROI）、特征矩阵、标签与建模代码中的任何一项，而这五项缺任何一项，AUC 0.767 都无法被外部复核。

同一处还有一层：`## Radiomics feature selection` 提到「The detailed information of the retained radiomics features is provided in Supplementary Table S1」，`## Supplementary Information` 也写「The online version contains supplementary material available at 10.1007/s00261-024-04562-8」。补充表存在，但只给出 6 个保留特征的名称与参数，不包含原始特征值。也就是说，可复现性所需的最小集合（原始影像 + 分割 + 特征矩阵 + 代码）里，本文一个都没有公开，而声明还写成「未分析任何数据集」。

### 软件版本与参数设置不足以让第三方重建流程

`## Radiomics feature extraction and selection` 写「Radiomics features were extracted using Python software version 3.0 (https://www.python.org) with the PyRadiomics package」。Python 3.0 发布于 2008 年，早已停止维护，PyRadiomics 也不支持这一版本；作者想写的很可能是 3.10 或 3.x 中的某个具体版本，但文本给出的是一个不可能的组合。PyRadiomics 自身的版本号（不同版本的特征定义与默认参数有差异）完全没有出现。分割软件给了准确版本（3D Slicer 4.13.0），统计软件给了 R 4.2.2，但 R 侧用到的包（Boruta、pROC、rmda 之类）一个都没列版本，而 Boruta 的默认参数在不同版本间有变化。

预处理参数同样含糊。重采样到 1 × 1 × 1 mm 是明确的；「grayscale conversion was applied with a bandwidth of 25」没有说明 25 的单位（多半是 HU 的 bin width），也没有说明是否做了强度归一化或 Z-score；LoG 的 σ 给了 3、5、7（单位应为 mm），滤波后的特征命名规则未提。这些细节决定了特征能否被复算，而影像组学的可复现性争议大多集中在这些参数上。

还有一处可以直接核对的错漏：小波变换的组合被写成「LLL, LLH, LHL, LHL, LHH, HLH, HHL, HHH」，其中 LHL 出现两次，而八种组合里的 HLL 缺失。这不影响模型本身（软件不会因为正文写错而少算），但它说明这段参数描述是从别处抄录后未做核对，读者无法据此判断实际启用了哪几组小波特征。

### 图注与正文的对应关系有多处错位

Fig. 1 是患者筛选流程图，`## Patients` 只写「A flow chart of patient selection is presented in Fig. 1」，正文没有给出任何筛查数字（初筛多少、排除多少、因何排除）。流程图里的数字因此无法在文本中核对，而这恰恰是回顾性研究里最需要文字复述的一处。

Fig. 2 的图注写「a PNI-positive ESCC in a 70-year-old male (a-d) and a PNI-negative ESCC in a 60-year-old female (f-i)」，随后又描述「(d, i) 3D regions of interest (ROIs) after refinement」与「Corresponding histopathological slices of the PNI-positive (e) and PNI-negative (j) tumors」。第一个病例占 a 至 e 五个面板，第二个病例占 f 至 j 五个面板，图注开头的 (a-d) 与 (f-i) 各少算一个面板，且 (e) 与 (j) 在句中被单独补述。这种编号方式会让读者在对照图像时反复出错。

Fig. 8 的图注问题更大：「The black horizontal line represents no patients as PNI-positive, and the grey line represents all patients as PNI-positive. The colored lines for each model respectively illustrate the net benefit for each patient based on different radiomics models. The closer the decision curves are to the black and gray curves, the lower the clinical decision net benefit of the model.」前两句是标准的 DCA 图注，第三句把「接近黑线与灰线」笼统地说成净收益低，而黑线（全部不治疗）与灰线（全部治疗）在不同阈值区间代表完全不同的参照，不能合并成一句。紧接着又说「the RF-radiomics model had a higher net benefit compared to the other two radiomics models within a wide range of risk thresholds」，与第三句的方向关系没有交代清楚。

Fig. 7 声称「the RF-radiomics model demonstrates the best calibration in both the training and test cohorts」，但正文没有给出任何校准指标——没有校准斜率与截距，没有 Brier 分数，没有 Hosmer–Lemeshow 检验。「best calibration」是目测曲线的结论，无法量化，也无法复核。

### 报告规范缺位：没有 STROBE，也没有影像组学专用清单

全文没有声明遵循 STROBE、TRIPOD 或影像组学研究的专用报告清单（如 RQS 或 CLEAR）。对这一类研究，清单要求的关键项包括：研究类型（回顾性/前瞻性）、样本量与事件数、缺失数据、特征筛选的数据集归属、超参数与调参方式、模型完整方程或可执行代码、校准与判别指标、外部验证情况。本文在这些项上或缺失或含糊，而上一条所列的可复现性问题正对应清单里的核心条目。

补充材料的方向也不对：S1 只给保留特征的名称，没有给分割协议（窗宽窗位、是否包含坏死、边界判定规则的具体表述）、没有给特征筛选每一步的中间特征列表、没有给三个模型的参数。相比之下，作者在正文里花了一整段讨论「wavelet-transformed features predominated ... comprising 3 out of 6 features」与「The second-ranked feature in importance is Coarseness derived from the LBP transformation」，这些叙述只有在特征矩阵公开时才可验证。

### 摘要、讨论与结论段的三套语气

同一篇论文对同一个结果给出了三种强度的表述。摘要写「CECT-based radiomics analysis, particularly utilizing the RF, can noninvasively predict the PNI in ESCC preoperatively」，是确定的断言；`## Main points` 写「This large retrospective study demonstrated that ... can noninvasively predict」，加了 demonstrated 与 large 两个强化词；讨论写「radiomics analysis should be used to guide treatment planning」，是规范性主张；而全文最后一段却写「radiomics features derived from preoperative CECT images show promise as a non-invasive approach ... While further validation is needed」。show promise 与 can predict、should be used 之间隔着整个证据强度的量级差。

作者显然知道需要外部验证（`## Limitations` 第二条明确写了「this study lacked an external validation cohort」），但在摘要与要点里没有把这个限定带过去。对只读摘要的临床医生，得到的信息是「可以用」，而作者自己的结论段说的是「有前景、尚需验证」。这不是措辞偏好，而是同一份文本内部的不一致；审稿流程本应在这里要求统一。

语言层面还有几处可以指出的问题：摘要 Methods 写「to preidict the PNI status」，拼写错误；引言写「with the highest incidence rates in Eastern Asia, followed by and Eastern and Southern Africa」，句子结构断裂；`## Statistical analysis` 把敏感度、特异度、准确率、PPV、NPV 的定义在正文与表注里各写一遍，属于重复；「radiotherapy」与「adjuvant therapy」在同一段里交替使用，未说明是否同指术后辅助放疗。

### 伦理、资助与作者贡献

`## Patients` 写「This retrospective study received approval from the Ethics Review Board of the Fourth Hospital of Hebei Medical University, and the requirement for written informed consent was waived」，有审批单位，但没有批号。`## Declarations` 下只有 `## Competing interests` 一项，声明无利益冲突；全文**没有资助（Funding）段落**，也没有说明研究是否有经费支持。对一项需要 PACS 调阅、双人分割、病理复核的影像组学研究，资助信息的缺失会让读者无法判断资源来源，也无法排除设备厂商参与。

作者贡献写得较具体：Y.L、X.W、X.G、L.Y、G.S 撰写正文并制作八张图，YL、A.Z、H.D、X.Z、A.M、S.L 收集临床病理与 CT 数据，J.R 完成统计分析，X.W 审阅并批准投稿版本。文末还注明「Xiangming Wang and Andu Zhang have contributed equally to this work and should be considered co-correspondent authors」。这一段是本篇中较为规范的部分，唯一缺口是没有指定数据保管人。

### 无法核实（需补充材料）

是否有资助；伦理批号；筛查、排除与纳入的逐级人数；分割协议的具体规则（窗宽窗位、坏死区处理、边界判定）；特征筛选各步的中间列表；三个模型的完整超参数与随机种子；scanner 与 PNI 的交叉分布；校准的量化指标；外部验证计划；原始 DICOM、ROI 与特征矩阵是否可申请获取（当前声明为「未分析任何数据集」）。以上均无法从正文核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，无法据此确认评审结论。所据文本是 PMC 正文 HTML 而非出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法从版式判断这是出版方定稿还是接收稿；文本保留了 Springer Nature 的 Publisher's note，可确认已进入正式出版流程。期刊采用何种评审形式（开放评审、单盲或未声明）在正文中没有交代，也没有评审历史链接，无法核实。是否存在预印本、勘误、更正或版本更新，正文与元数据均未提供，无法核实。

DeepSeek
