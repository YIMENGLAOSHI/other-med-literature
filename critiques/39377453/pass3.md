# 人心室类器官模拟伴炎症反应的心肌缺血／再灌注损伤（Cell Proliferation，2025）
证据基础：全文（Cell Proliferation，2025；DOI: 10.1111/cpr.13762）

## 应该有什么、实际有什么

文末的标准段落只有三段：作者贡献、利益冲突声明、数据可得性。缺的是伦理声明与资助声明——这两段不是可选项。Cell Proliferation 属 Wiley 旗下，投稿系统要求所有涉及人源材料的研究提供伦理批件号与知情同意陈述；本文使用了人诱导多能干细胞系与人胚胎干细胞报告系，属明确需要伦理审批的范围，却全篇未见批件号、未见干细胞研究监督机构（如胚胎干细胞研究伦理委员会）的意见、未见供者知情同意的说明。方法段里只有一句"the hiPSCs line ZB11AOF was sourced from biobank of Shanghai East Hospital, and the MYL2-Venus hESCs reporter line was sourced from Shanghai Institute of Nutrition and Health"，来源写得清楚，合规信息完全空白。资助声明同样缺席，全文没有任何基金编号，读者无法判断这项与 Anifrolumab 相关的工作是否受相关企业资助。

## 干细胞研究的特殊合规

与一般细胞系不同，hESC 与 hiPSC 的使用在多数学术出版规范中要求三项：细胞来源机构伦理委员会的批准、供者对"用于研究并可能发表"的知情同意、以及使用机构对本单位研究的批准。本文三项都未呈现。MYL2-Venus 报告系来自中国科学院上海营养与健康研究所，属建立后对外共享的资源，通常有材料转移协议（MTA）与原始伦理批件；ZB11AOF 来自医院生物样本库，通常有样本库的伦理批号。这些都可以写出来而不涉及隐私，缺位更可能是不规范而非不可披露。对读者而言，这一空缺的实际后果是：无法判断这两个细胞系的来源是否符合《干细胞研究伦理指导原则》与期刊政策，而细胞系来源的合规性是类器官研究结论可被采信的前提之一。

## 细胞质控的报法

文中写"Tests for mycoplasma contamination were conducted regularly"，但未给检测方法（PCR、荧光染色还是培养法）、未给检测时间点、未给结果。多能性未验证：没有 OCT4、NANOG、SOX2 的免疫荧光或流式比例，没有畸胎瘤试验，没有核型（G 带或 SNP 阵列）。这三项在 hPSC 论文中属于"入场券"级信息，缺失一项都会让审稿人质疑分化起点的可靠性。相比之下，分化终点的表征做得较全（MYL2、IRX4、NR2F2、NPPA、TNNT2 的转录本，MYL2-Venus 流式，TNNT2／CD31／VIM／FAP 免疫荧光），起点与终点的详细程度不成比例。

## 图注与数据的对应

几处需要核对。其一，样本量不统一：Fig. 1C 的搏动率为 n=7、1D 的直径为 n=12、1H 为 n=5；Fig. 2C 为 n=5、2E 为 n=7、2F 为 n=6；Fig. 6E 的 LDH 为 n=4 而其余为 n=5，样本量差异未说明。其二，图注的统计方法与正文部分不一致：正文写三组以上用单因素方差分析加 Bonferroni，而 Fig. 3 与 Fig. 4 的部分比较标注为"unpaired t-test"，Fig. 4D–F 是四组设计却未说明两两比较的范围。其三，PCA 的描述"excellent batch-to-batch reproducibility"没有任何量化指标（无批间相关系数、无方差分解），也没有说明每组测了几个类器官、几个批次。其四，Video S1–S3 作为动态证据支持搏动与形态，但正文未说明录制条件（帧率、温度、是否加药）。

## 术语与命名

三组术语混用需要统一。"ventricular cardiac organoids"与"chambered cardiac organoids"在文中交替出现，前者强调心室身份，后者强调腔室结构，两者在本文中指同一批对象，但读者会误以为是两类模型。方法段写"MLC2v-Venus positive cells"而在结果与图注中一律写"MYL2-Venus"，MLC2v 与 MYL2 是同一基因的两种写法，混用会造成检索困难。"Tohoku Hospital Paediatrics-1 (THP-1)"这一展开在文献中不常见（通常直接写 THP-1），虽不算错，但会让人怀疑是否与其他细胞系混淆。"Anifrolumab ... using the concentration of 1 and 10 μg/mL during the reoxygenation phase as reported"——"as reported"未给文献编号，剂量依据不可追溯，这在药物实验部分属实质缺失。

## 报告规范的选择

类器官与干细胞模型目前没有专属的报告清单，可借用的有 ISSCR 的干细胞研究标准（涉及细胞鉴定、多能性验证、伦理）与 ARRIVE 中关于实验单元与重复的定义（本文无动物，但"独立重复"的定义可参考）。若按 ISSCR 标准核对，本文缺多能性验证、缺核型、缺伦理批件；若按"实验单元"的要求核对，本文的 n 定义含糊（同批 8 至 16 个类器官取一份样本，n 指批次还是类器官未明说），MEA 的 23 个电极被当作独立样本，属伪重复。这两项都不难改：把 n 明确为"独立分化批次"，把电极层面的数据先按类器官取均值再做统计，结论不会变，但推断的合法性会提高。

## 数据可得性

这一项是本文最值得肯定的地方：RNA 测序数据已提交 NCBI SRA，登录号 PRJNA1068258，正文明确写出；其余数据"available from the corresponding authors upon reasonable request"。在五篇同类工作中，明确给出公共库登录号的并不多见，这一点应当记入正面评价。可以更好的是：把差异基因清单、GSEA 的完整输出、流式原始 fcs 文件与 MEA 原始波形作为补充材料，而不只是"合理请求"。此外，图像数据的原始文件（共聚焦的 nd2／lif、钙成像的序列帧）若能部分公开，对"独立重复"的核查帮助很大。

## 利益冲突

声明为"作者声明无利益冲突"。考虑到本文验证的是 Anifrolumab（阿斯利康的上市药物，由 MedChemExpress 供应），且资助信息完全空白，这条声明的证明力依赖于资助信息的透明；资助段缺失使这一声明无法被独立核验。这并不等于存在利益冲突，但在出版规范上属于"应当披露而未披露"的情形。相对而言，作者在讨论中主动写明"未来需研究 Anifrolumab 在体的剂量、药代与给药方式"，这一自我限定是诚实的，也间接说明作者清楚本文尚未触及转化环节。

## 版本与同行评审状态

本文为 Cell Proliferation 2025 年正式发表版，DOI 10.1111/cpr.13762，文首有摘要与一段图形摘要式说明，文末含 Author Contributions、Conflict of Interest Statement、Supporting Information 与 Data Availability Statement，符合 Wiley 该刊的结构。可以确认的是：这是定稿版，未见预印本编号，未见"部分数据曾以会议摘要发表"的说明；RNA-seq 数据已存公共库（PRJNA1068258），版本可追溯。无法确认的是：是否公开同行评审记录（Wiley 部分期刊提供 peer review 附件，本文正文未见链接）、审稿轮次、是否有统计审稿人参与、以及伦理审批的实际状态（因正文未提供任何批件号，无法判断是"未获批"还是"获批但未写"）。因此对"有无评审记录"只能答为无法核实；对"是否定稿版"可答为是。

## 可复现性清单

已经给足的部分：分化时间轴（第 1、0、2、6、8、21 天）、每个阶段的因子与浓度、换液节奏、H/R 的气体浓度与时长、THP-1 的接种密度、Anifrolumab 的两档浓度、MEA 与钙成像的仪器型号与参数（Maestro Edge；Fluo-4 AM 5 μM、30 Hz、ImageJ 1.54g、Origin 9.8）、RNA-seq 的建库试剂与测序平台（NovaSeq6000）、差异分析的阈值（FDR<0.05、|FC|≥1.5）。缺的部分：细胞系的伦理批件与多能性质控、支原体检测结果、类器官的批次数与每批测序样本数、抗体货号（部分给了，如 TNNT2 ab45932，但 FAP、MYL2、MYL7 只给公司未给货号）、Anifrolumab 剂量依据的文献、同型对照的设置。对一份以"平台"自居的论文，缺的这几项恰好是别人能否把平台搭起来的关键。

DeepSeek
