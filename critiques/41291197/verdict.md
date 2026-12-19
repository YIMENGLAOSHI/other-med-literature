# 升高的 PEDF 通过下调 SNARE 复合物抑制 GSIS 促进糖尿病发生（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09061-0，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **全文立论起点的那张人源图，组织来源在文本里对不上（第一遍发现，最要害）**：Fig. 1 图注只写 "Relative mRNA levels of SERPINF1 from healthy control (18.5 ≤ BMI < 24), overweight (24 ≤ BMI < 27), obesity (BMI ≥ 27) and obesity with T2DM patients (n = 15, 37, 14 and 10, GSE50398)"，通篇没有出现"胰岛"二字；正文却写成 "the islet SERPINF1 levels in patients with obesity and T2DM were increased"，摘要在第二句直接写 "upregulated in the islets of patients with obesity and T2DM"。而论文的问题意识恰恰是"PEDF 在胰岛 β 细胞里的作用不清楚"。组织来源未标注，这个前提就无法核对；obesity with T2DM 组仅 10 例，四组按 BMI 切点划分而非按糖代谢状态，无年龄、性别、用药分布，无协变量调整。以此为起点推出"PEDF 升高促进糖尿病发生"，第一步就超出了数据能承载的范围。

2. **剂量与终点两头都越界：模型是组成型全身过表达，终点只是糖耐量受损，标题却写糖尿病发生（第二遍发现）**：PEDF-TG 是 "PEDF-ROSA26 Knock-in" 品系，全身组成型表达，并非 β 细胞特异；体内表型全部在这一个背景上取得，作者却用 "PEDF inhibits insulin secretion by β-cells both in vivo and in vitro" 把结论直接收到细胞层面。另一端，判定表型的只有口服葡萄糖耐量与空腹血糖，没有糖化血红蛋白、没有随机血糖、没有按诊断标准的糖尿病判定；6 月龄 "not markedly altered (Fig. S1B–D)"，9 月龄起才出现异常，敲除组连空腹血糖都没变（Fig. 1J）。更棘手的是剂量：讨论里要靠"生理浓度促进、病理浓度抑制"来和解 BRIN-BD11 的相反报道，而 rPEDF 的工作浓度全篇未报，Methods 只有 "obtained as previously describe"。用来划界的那个变量，是唯一没有数值的变量。

3. **机制第四环没有干预证据，而摘要把整条链的箭头写反了（第三遍发现）**：标题句式的落点是"PEDF 通过 FOXO1 下调 SNARE"，但这条链上只有 p-Akt→p-FOXO1 一段做了药理回补（740 Y-P，Fig. 5C、D）；FOXO1→三个 SNARE 基因既无 FOXO1 敲低/活化突变体的回补，也无启动子结合实验，支持它的只有 mRNA 与蛋白同向下降加核转位比例升高，却被写成 "through transcriptional regulation" 与 "through FOXO1"。报告层面同步失守：摘要原句 "PEDF suppressed GSIS by downregulating the SNARE complex, which suppresses the PI3K/Akt signaling pathway" 的 which 指向前者，读起来是 SNARE 抑制 PI3K/Akt，与正文方向相反；Fig. 1 图例 "*p < 0.05 … * vs WT-KO-CD, # vs WT-KO-HFD" 让星号同时承担阈值与组别两种功能，三组比较下读者无法反解任何一颗星。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**，如需引用，只能这样写：在雄性 C57BL/6J 小鼠中，组成型过表达 PEDF 可损害葡萄糖负荷后的胰岛素分泌，并伴随胰岛 tSNARE 组分（Syntaxin 1A、SNAP25、VAMP2）表达下降与 FOXO1 核滞留增加；该表型在 PEDF 敲除与 PEDF 中和抗体两条反向上得到同向支持，但不足以支持"PEDF 升高促进人群糖尿病发生"，也不足以认定 FOXO1 对 SNARE 的直接转录调控。

理由：这篇论文的实验骨架是扎实的——正向（PEDF-TG）与反向（PEDF-KO+HFD、PEDF 中和抗体 0.4 mg/kg/day 15 天）三套在体模型方向一致，加上离体原代胰岛灌洗与两株 β 细胞系，构成少见的"多模型同向"结构；未裁剪的原始印迹图随补充材料公开，这在 western 密度极高的论文里是实质性的可核查性加分；PEDF 与肥胖、胰岛素抵抗的关联有既往文献支撑，本文把落点从"胰岛素抵抗"推进到"胰岛素分泌"，问题选得准。降级的三个理由分别是可核查性（人源组织来源）、外推性（组成型全身过表达 + 糖耐量替代终点）与机制完整性（第四环缺干预），三者叠加使结论必须收窄，但不至于推翻核心观察。之所以不是"低"，是因为体内外方向一致且反向模型齐全；之所以不是"高"，是因为标题与摘要的承诺明显超出实测，读者若照摘要引用会连带引用一个本文未测的临床终点。

**无法核实清单**

- GSE50398 的样本组织来源（是否胰岛）、样本-分组映射与四组临床变量分布
- PEDF-TG 与 WT-TG 的血浆 PEDF 浓度倍数；rPEDF 在细胞实验中的工作浓度与体内暴露量
- HFD 三组真实入组数是 7 还是 8（方法节 7、Fig. 1 图注 8、Fig. 2 图注 7）
- 胰岛素生成指数的原始公式，以及图注 ΔG/ΔI 与正文 ΔI/ΔG 孰为作者本意
- 胰岛素耐量试验的胰岛素剂量、注射途径、取样时间与检测平台
- 离体灌洗释放率的归一 basis（胰岛枚数/蛋白量/DNA）
- siATGL 的敲低效率数值（正文只指向 Fig. S6D，未给百分比）
- 动物分组是否随机、表型判读是否盲法、样本量如何确定
- 胰岛 β 细胞质量、胰岛素总含量、凋亡与增殖指标的定量
- PEDF 作为"诊断标志物"的任何诊断性能数据（无 ROC、无阈值、无验证队列）

**最关键的三条修改建议**

1. 把 Fig. 1A 的组织来源写进图注与正文，并附 GSE50398 的样本-分组映射表；若该数据集并非胰岛，摘要与 Discussion 中所有 "in the islets of patients" 的表述必须改为"在受试者外周样本中"，同时删去或改写以"胰岛内 PEDF 升高"为前提的立论句。obesity with T2DM 仅 10 例的比较应补做年龄、性别、BMI 的协变量调整，或明确降级为描述性观察。

2. 补一组浓度-反应实验：rPEDF 在 0（溶剂）、生理浓度、病理浓度三档下分别测 GSIS、p-Akt(S473)、p-FOXO1(S256) 与三个 SNARE 组分，用同一体系复现 BRIN-BD11 的相反结果并给出转折点；同时在 Methods 中报告 rPEDF 的实测浓度（内毒素水平、纯度用 SDS-PAGE 而非 BCA）。这一组数据同时能解掉"首次"声明与文献冲突两个问题。

3. 补 FOXO1 的干预实验以闭合第四环：在 β 细胞中分别做 FOXO1 敲低与 S256A（核滞留）突变体，观察三个 SNARE 基因的 mRNA 与蛋白是否随之改变、rPEDF 的效应是否被取消；有条件时加 ChIP-qPCR 或启动子荧光素酶报告。若不做，则需把摘要、小节标题与 Discussion 中 "through FOXO1" "transcriptional regulation" 一律改为"伴随"或"相关"，并删去 "elucidated the key regulatory molecules and mechanisms" 的表述。

DeepSeek
