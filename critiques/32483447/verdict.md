# Kindlin-2 缺失导致小鼠致死性肠梗阻（*Theranostics*，2020）
证据基础：全文（*Theranostics*，2020；DOI: 10.7150/thno.46553）

## 结论汇总

**三条核心问题**

1. **机制把"相关"写成"因果"，钙通路的三段链条有两段是空的（第二遍发现，最要害）**：摘要写 "Loss of Kindlin-2 ... jeopardizes the contraction of adult smooth muscle by blocking Ca2+ influx that leads to intestinal obstruction"。三段链条中，Kindlin-2→STIM1/S100A14 有 qPCR 与免疫印迹（Fig. 7F–7H）；S100A14/STIM1→钙内流只有单波长 Fluo-3 信号（Fig. 7A、7B，且方法写 "4 mM Fluo3-AM" 与 "100 mM Angiotensin"，单位明显有误）；钙内流→收缩力下降则完全没有回补实验。全文没有一次在 Kindlin-2 缺失细胞中过表达 STIM1 或 S100A14 看钙信号与牵引力是否恢复，也没有单独的 S100A14 敲低。这条链目前是一组同向变化，而非被验证的因果序列。

2. **死因被排他性地认定为肠梗阻，而血管与营养两条替代解释都在现场（第二遍发现，重要）**：Discussion 的原话是 "iKO mice died from severe intestinal obstruction, not vascular dysfunction"，可同篇数据显示收缩压与舒张压显著下降、离体主动脉环收缩减弱、体重低 33.1%（"19.2 ± 3.35 g vs. 28.7 ± 0.3 g, n = 4"）。文中没有解除梗阻的实验（减压、促动力药、软化粪便），没有 pair-feeding 或补液对照，也没有梗阻段连续切片。在三条通路同时存在时只认定其一，属推论而非观察。

3. **统计报告与单位错误让关键数字难以复核（第一遍与第三遍各发现一半，重要）**：Methods 承诺 "The details of the statistical analysis ... are presented in the corresponding figure legends"，但图注未随文本抽出，n、误差棒、检验名称大面积缺失；生存数据只有 "all iKO mice (n = 11) died before day 40" 一句，没有 log-rank、中位生存或风险比；体重那组两组方差相差约一百二十倍却未见方差检验结果；"Protein lysates (40 mg)"、"10 mΜ" 等四处单位错误按字面无法执行。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。

可复制的引用措辞：**"该研究用 SM22α-cre 与他莫昔芬诱导的 MYH-cre 两套小鼠模型显示，平滑肌特异性敲除 Kindlin-2（Fermt2）导致胚胎在 E14.5 死亡并伴平滑肌标志物（Myh11、α-SMA、CNN）下调与 TUNEL 阳性增加；成体诱导敲除后小鼠出现体重下降、全肠传输时间延长约三倍、结肠扩张与血压降低，并在诱导后第 33 至 40 天内全部死亡；离体主动脉环与空、回肠环对苯肾上腺素与乙酰胆碱的反应减弱，肌原纤维变短、纤维直径减小。上述结果支持 Kindlin-2 对平滑肌结构与收缩功能是必需的，但'经 S100A14/STIM1 抑制钙内流'仍属相关证据，'死于肠梗阻而非血管功能障碍'亦未被实验排他验证。"**

理由：表型部分的工作量是实在的。两套模型互补（发育期组成型敲除与成体诱导敲除）、表型从整体（生存、体重、传输时间、血压）到组织（H&E、IHC、TUNEL）再到超微结构（TEM）与功能（myograph、牵引力显微）逐层下降，Kindlin-2 的敲除效率在蛋白水平有验证（Fig. 3H、"Kindlin-2 level dramatically decreased in Kindlin-2fl/wt; MYH-cre+ and iKO colons"），方法和抗体货号、qPCR 引物序列都给了，Methods 的统计段落也写了正态性与方差齐性检验的流程。这些使它成为一份可用于"Kindlin-2 与平滑肌"命题的可靠表型描述。扣分主要在解释层：机制链条缺回补，死因认定缺排除实验，胚胎表型可能混入 SM22α-cre 的内皮活性，以及单位与统计报告的疏漏。作为"肠梗阻表型模型"引用是成立的，作为"CIPO/MMIHS 机制模型"引用则超出现有证据。

**无法核实清单**

- 各图每组小鼠只数、独立实验次数与误差棒定义（图注未随文本抽出）；
- 生存分析的方法与结果（现仅描述性文字）；
- 体重曲线的方差齐性检验输出；
- 梗阻段组织学与肠神经系统评估；
- 内皮中 Kindlin-2 的敲除验证；
- Kindlin-2 蛋白丰度的梯度定量（杂合子剩余比例）；
- 钙成像的实际染料/配体浓度与独立细胞制备次数；
- RNA-seq 的差异基因阈值、基因列表与数据登记号；
- Supplementary Figure S1–S5、Table S1–S3 的实体内容；
- 参考文献表、数据可得性、利益冲突声明与动物伦理批号。

**最关键的三条修改建议**

1. **补一次钙通路的回补，把因果链接上**：在 Kindlin-2 敲低的 PVSMC 中分别回补 STIM1 与 S100A14，测 AngII 诱导的钙信号（改用双波长比值或 Cal-520 加锰淬灭）与牵引力，看是否恢复；同时单独敲低 S100A14，看能否复制钙内流下降。若回补无效，摘要中 "by blocking Ca2+ influx" 必须改为"伴随钙内流下降"。
2. **把死因从断言改成可检验的结论**：增设 pair-feeding 与补液对照组，报告梗阻段的连续切片与肠神经节评估，并用肠段特异（如Acta2-creER 或 Vil1 以外的肠平滑肌驱动）敲除排除血管因素；生存数据补 Kaplan-Meier 与 log-rank，事件定义写清是否包含伦理终点处死。
3. **重排统计与单位**：逐图补齐 n、误差棒定义与检验名称；浓度-反应曲线改做非线性拟合，报告 pEC50 与 95% CI 而不是单点阈值；修正 40 mg、4 mM、100 mM、10 mΜ 四处单位，并在方法中补上遗传背景、回交代数、他莫昔芬注射体积与张力归一化方式。

DeepSeek
