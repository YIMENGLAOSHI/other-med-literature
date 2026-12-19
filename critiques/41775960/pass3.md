# 肠道菌群代谢紊乱与冠状动脉旁路移植术后心房颤动相关（*npj Cardiovascular Health*，2024）
证据基础：全文（*npj Cardiovascular Health*，2024；DOI: 10.1038/s44325-024-00003-z）

## 第三遍：报告规范、数据政策与文档细节

### 基线数据全在补充表，正文只剩结论

正文对基线特征的交代只有三句：男性占 54.8%、POAF 组住院更长（P<0.05）、性别接近显著（P = 0.055），其余全部指向 Supplementary Table 1 与 2。这在观察性研究里可以接受，但代价是正文无法自证"匹配后两组可比"。按 STROBE 的要求，应至少给出匹配前后关键变量的分布（年龄、LVEF、手术类型、合并症）与标准化均数差，而不是只给一句"no statistical differences were observed"。预后/诊断类研究的报告规范（STARD、TRIPOD）还要求写清候选变量的来源、缺失数据的处理与模型的最终形式；本文对缺失值一字未提，也未给出随机森林的最终树结构或变量重要性排序的完整列表。

### 数据与代码声明形同虚设

Data availability 只有一句"available upon reasonable request"；Code availability 一段把同一句话又写了一遍（"The data in this study are available from the corresponding author..."），既没有代码仓库，也没有分析脚本。这与期刊所属出版集团的政策不符：16S rRNA 扩增子原始测序数据通常须存入 ENA/SRA，代谢组数据须存入 MetaboLights 或同类库，并在文中给登录号。全文没有任何登录号，也没有说明测序平台、16S 可变区、引物序列与参考数据库——这几项是微生物组研究可复现性的底线，缺了它们，别人连"你测的是哪一段"都无法确认。

### 方法细节的两处空白与一处笔误

其一，验证队列的时间写作"between January 2023 and January 2023"，起止同月，显然有误（按上下文应为 2023 年全年，或 2022 年末至 2023 年初）。其二，手术与围术期信息缺失：是否体外循环、主动脉阻断时间、麻醉与镇痛方案、β 受体阻滞剂与他汀的使用比例，这些都与 POAF 直接相关，也与肠道菌群（尤其是质子泵抑制剂）相关。其三，POAF 监测写"continuous 24-h cardiac monitoring after surgery until discharge"，但未说明出院后是否继续随访，而讨论中又提到"POAF manifests as a distant postoperative relapse"，前后不完全对应。

### 写得好的地方

图注质量在同类论文中偏上：ROC 曲线明确标注"AUC value under the ROC curves and its 95% CI are shown"，交叉验证给出 100 次、置换检验给出 1 000 次，PCA/PLS-DA 的模型选择标准（累积 R² > 0.5、Q² 不再上升）也写进了 Methods。代谢组的质控（QC 样本、缺失率 10%、RSD 20%）写得具体，火山图的阈值（fold change > 2 或 < 0.5，校正 P < 0.05）明确。这些是可以用作模板的部分；可惜同一套严谨度没有平移到微生物组与预测模型的报告上。

### 伦理与资助

Ethics statement 给出批准机构（北京安贞医院医学伦理委员会）与批号 2022128X，明确书面知情同意，并在 Subjects 一节重复了一次同样的表述——批号一致，重复不影响可信度，只是排版冗余。资助方面，作者贡献里有多人标注 Funding acquisition，但正文没有 Sources of Funding 或 Grant 段落，也没有列出任何基金编号，读者无从知道这项工作的资助来源。利益冲突声明为"no competing interests"，属常规。

## 版本与同行评审状态

所据文本为 PMC 全文（HTML 抽取），对应 *npj Cardiovascular Health* 的在线版本，含 Introduction 至 References 与 Supplementary information 条目，但没有卷期页码、没有收稿/接受/发表日期，也没有版权行，故无法确认具体版本号。元数据中 peer_reviewed 字段为空，本批判不据此认定已通过同行评审。该刊（Nature Portfolio 合作刊）是否随文公开评审文件、审稿人身份与轮次，在本批判可及的文本中无法核实；是否为预印本、有无更正或撤稿，同样无法核实。

DeepSeek
