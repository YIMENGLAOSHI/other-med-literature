# 通过多组学与异质图学习解析胰腺导管腺癌中髓系细胞驱动的生态位（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01673-x，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **moGT 用生存标签训练，再用它的 embedding 聚类得出「亚型」，然后比较亚型间的生存——整条论证是循环的（第一遍发现，最要害）**：「patients are classified into high- and low-survival groups based on the median survival time」是训练目标；随后「we obtained embeddings for samples ... performed unsupervised clustering with a Gaussian mixture model」得到四个亚型；结果节再把「Subtypes 2 and 4 ... rapid mortality (median survival < 24 months)」作为发现，并把「Subtype 2 presents a clinical paradox: despite its transcriptional similarity to the 'classical' phenotype ... unexpectedly poor clinical outcomes」当作核心卖点。嵌入既然在生存标签上优化，聚类自然按生存分开，所谓「反常」只是训练标签的回放。证明其独立价值需要不含生存监督的嵌入聚类，或在独立队列复现；两者都没有。

2. **去卷积与药敏预测共享同一个表达矩阵，二者的相关不构成独立验证；空间验证只有一张切片（第一遍与第二遍共同发现，最要害）**：BayesPrism 只以「the scRNA-seq data of myeloid cells」为参考去推断 278 例的髓系比例，未见包含上皮与基质细胞的全细胞类型参考，也未报告去卷积残差——未建模的部分会被强行分给髓系亚群。oncoPredict 则用同一份 bulk 表达谱推算 IC50，再与 EC 丰度求相关（Fig. 6F），两者的输入相同，相关可能来自共享输入而非生物学。空间部分只用了 GSE111672 的一张切片、一位患者，却写成「This spatial validation confirms the existence of our ECs」。

3. **核心功能主张缺少功能实验，且一处配体—受体配对在分子层面不成立（第二遍发现，重要）**：「THBS1+ monocytes putatively orchestrating immunosuppression」「blunts T-cell infiltration and enhances regulatory T-cell (Treg) stability」的全部依据是转录组特征与通路富集，没有 T 细胞共培养、没有 Treg 诱导、没有耗竭实验、没有 CD8/THBS1 共染。而「IL1B-ADRB2 signaling link」把白细胞介素 1β 与 β2 肾上腺素能受体配成一对——ADRB2 的天然配体是儿茶酚胺，IL-1β 不结合它；据此推出「单核细胞主动抑制肥大细胞脱颗粒」是把空间邻近读成了信号轴。

**可信度评级与判断**

评级：**中低**。判断：**需修正后引用；如需引用，只能这样写：该研究重新分析了 GSE155698 的 45,705 个髓系细胞，描述了 PDAC 肿瘤、配对血、癌旁与健康血之间髓系亚群的分布差异，提出 GBP5⁺ 中性粒细胞与 THBS1⁺ 单核细胞两个在肿瘤中富集的亚群，并用共丰度聚类定义了四个髓系生态系统；据此构建的 moGT 模型在 CPTAC 278 例上给出四个亚型。上述亚型与生存的关联、药敏推荐与「免疫抑制」功能判断均未经独立验证或功能实验支持。**

理由：工作量大、层次多，从单细胞注释、拟时序、调控网络、配体—受体推断，到 bulk 去卷积、图神经网络、药物反应预测、空间转录组，几乎覆盖了当前肿瘤生物信息学的全部常用模块；叙事也完整，两个亚群—四个生态系统—四个亚型—四类药物的链条环环相扣，读起来顺。

但这条链上的每一环都建立在上一环的推断之上，而没有任何一环被独立测量验证：亚群靠聚类与环境 RNA 未校正的表达定义，比例靠单一参考的去卷积得到，生态系统靠共丰度聚类，亚型靠生存监督的嵌入，药敏靠细胞系模型外推，空间靠一张切片。任何一环偏移，后面全部跟着偏移，而作者没有在任何一环设置「停下来验证」的节点。这正是此类多组学整合研究最典型的弱点，也是本文给出「中低」而非「中」的原因。

需要说明的是，文中并非没有可取之处。GBP5⁺ 与 IFIT1⁺ 中性粒细胞在肿瘤中富集、而在癌旁几乎缺如这一观察，方向与既往 PDAC 中性粒细胞研究一致；THBS1⁺ 单核细胞与 CCL4⁺ 巨噬细胞之间的转录相似性，也提供了一个值得追的假说；四个生态系统在空间上的区域偏好（恶性区 vs 间质区）与 Ro/e 结果方向一致，属于内部一致性证据。这些都可以作为假说来源引用，但必须剥掉「驱动」「orchestrating」「confirms」这层因果外壳。

**无法核实清单**

- moGT 的图结构定义、transformer 超参数与性能数值（准确率、AUC、C-index）；
- 十折交叉验证的方差与基线模型比较；
- 不含生存监督的嵌入聚类结果与外部验证队列；
- BayesPrism 的参考矩阵是否包含上皮与基质细胞，以及去卷积残差；
- 环境 RNA 校正前后的亚群比例；
- 中性粒细胞在原始数据中的占比与建库方式；
- n = 16/3 与 15/2 的差异原因；
- 空间分析所用切片数与 spot 数，是否做空间自相关校正；
- 生存分析的 HR、置信区间与多变量模型；
- T 细胞共培养、Treg 诱导、CD8/THBS1 共染等功能实验；
- oncoPredict 的校准与临床可达浓度的对照；
- Data availability 与 Code availability 声明。

**最关键的三条修改建议**

1. 拆掉生存监督的循环：用不含生存标签的图嵌入（仅用转录组、蛋白组与髓系比例建图）重新聚类，报告四个亚型是否仍能分开，并在独立队列（如 TCGA-PAAD 或 ICGC）中检验亚型与生存的关联；若能复现，再报告多变量 Cox 的风险比与置信区间；若不能，摘要中的「poor prognosis」应改为「与训练标签相关的分组」。
2. 让去卷积与药敏预测各自独立：BayesPrism 使用包含上皮、成纤维、内皮、T/B 细胞的全细胞类型参考，报告残差与拟合优度；药敏部分改用患者来源类器官或细胞系共培养验证亚型 2 对 NAMPT 抑制、亚型 4 对微管靶向药物的敏感性，或至少在真实用药队列中检验预测；若只能给出 IC50 排序，应明确标注为「假说」。
3. 补齐功能与空间证据：至少增加 T 细胞增殖抑制共培养与 CD8/THBS1 共染，验证「免疫抑制」；空间验证扩展到多张切片与多位患者，并说明去卷积残差；修正「IL1B-ADRB2」这一配对，改为「表达 IL1B 的细胞与表达 ADRB2 的肥大细胞在空间上邻近」；同时公开 moGT 代码、超参数与 Data availability 声明。

DeepSeek
