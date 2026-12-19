# 炎症细胞经 MMP9 加速颈动脉钙化：单细胞分析证据（*Frontiers in Cardiovascular Medicine*，2021）
证据基础：全文（*Frontiers in Cardiovascular Medicine*，2021；DOI: 10.3389/fcvm.2021.766613，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 标题的"加速"在全文找不到时间轴

标题断言"Inflammatory Cells Accelerated Carotid Artery Calcification via MMP9"，"accelerated"是一个速率概念，需要至少两个时点或一个剂量-时间关系才能成立。全文的数据结构是：一批颈动脉内膜切除标本的横断面单细胞图谱、一套体外细胞系的基因表达比较、一份人群血清指标与冠脉钙化的单次检查。三者都不含时间维度，也没有任何一组观察到钙化"变快"。可以支持的说法是"钙化核心中该类细胞比例更高、MMP9 表达更高"，这是共存与富集，不是速率。摘要与结论把这个副词当作既定事实使用，读者会误以为研究设计里有随访或动力学测量。

### 讨论里出现了一个本研究没有做的实验

讨论写"In our derived results, inhibition of MMP9 inhibited the conversion of VSMCs into macrophage-like cells, delayed bone and cartilage differentiation and affected the formation of atherosclerotic calcified core plaques"。本研究从未抑制 MMP9：实验只有 RELA 敲除（且表述在 knockdown 与 knockout 之间摇摆），没有任何 MMP9 抑制剂、没有 MMP9 敲低、没有 rescue。句中"our derived results"把一句本该属于他人文献或推测的结论挂在了自己的数据上。这一句是整条机制链的关键一环——RELA→MMP9→表型转变——而它恰恰是唯一没有实验支撑的一环。同样越界的是结论段"The role of MMP9 in promoting atherosclerotic plaque calcification was validated based on the MESA database"：MESA 提供的是血清 MMP9 与 Agatston 评分的并存关系，不能"验证"促进钙化的作用。

### 没有任何钙化终点，只有替代标志物的 mRNA

体外部分测的是 RELA、MMP9、BMP2、LGALS3 四个基因的表达量。BMP2 被当作成骨方向的标志，LGALS3 被当作巨噬细胞表型的标志，但全文没有钙沉积测定（茜素红、钙含量、碱性磷酸酶活性），也没有成骨/成软骨标志物组合（如 RUNX2、SPP1 之外的时间序列）。换句话说，"钙化"这一终点在实验层面从未被测量，它是由两个转录本的变化推出来的。对一篇标题含"calcification"的文章，这是替代终点与硬终点之间最大的一次跳跃；而 BMP2 升高本身在炎症刺激下也可独立发生，未必指向矿化。

### MMP9 的"中心性"是 STRING 网络的度数，不是因果位置

支持 MMP9 关键的证据是一句网络描述："there are 629 relational pairs, of which MMP9 is involved in 29 pairs, and other proteins that are more involved are CXCL8, FN1 and CCR7"。这句话自己就否定了"中心"：按参与对数排，CXCL8、FN1、CCR7 都比 MMP9 多。文中没有报告任何中心性指标（度中心性、介数、紧密度），也没有说明为何在某蛋白连接数并非最高时仍选 MMP9 作为枢纽。STRING 的边来自文献与数据库注释，研究热度直接转化为度数——MMP9 在血管生物学中被研究得多，边自然多，这与它在本次数据中的功能重要性无关。以这样一个网络的形状来选定后续验证对象，等于用文献密度替代数据证据。

### 上游转录因子是"查"出来的，不是"推"出来的

追踪上游的写法是：把簇 7 的差异基因导入 TRRUST version 2，"to obtain the transcription factors regulating the differential genes"，结果是"NFκB1 and RELA regulated the highest number of downstream"。TRRUST 是人类与小鼠转录调控关系的文献curation数据库，因此这一步的输出等于"在已有文献报道中，哪些 TF 调控了这批基因"。它不能证明在本样本中这些 TF 处于活跃状态：没有 TF 活性推断（如 SCENIC、DoRothEA）、没有染色质可及性数据、没有 RELA 磷酸化或核转位的测量。RELA 被选中做后续实验，依据是数据库的调控条目数，而不是这批细胞的调控状态。这也解释了为何后续验证只能验证"RELA 敲掉后 MMP9 下降"，而不能验证"RELA 在钙化核心中被激活"。

### MESA 换了一个器官，也换了一个问题

单细胞部分研究的是颈动脉斑块，人群部分用的是冠状动脉 Agatston 评分。颈动脉与冠状动脉钙化在危险因素上高度相关，但两者的病理进程、管壁结构与临床意义并不等同，用一个部位的钙化去支撑另一个部位的机制，需要至少一次同部位的影像对照。更根本的是问题被换掉了：MESA 分析回答的是"血清 MMP9 高的人是否更常有冠脉钙化"，属于人群关联；而文章要论证的是"斑块内的 MMP9 推动 VSMC 表型转变"，属于细胞机制。人群层面的并存关系无法区分"MMP9 导致钙化"与"钙化与炎症同时推高 MMP9"——后者在生物学上同样自然，因为 MMP9 本身是炎症下游产物。文中对此只有一句"a causal relationship could not be demonstrated"，但这句话与其标题、结论的语气并不一致。

### 三例患者的比例差异没有检验，还混着组织解离偏倚

比例证据来自三名患者的钙化核心与配对邻近组织（共 6 个样本）。Figure 2E 展示 20 个簇在两组间的比例变动，正文用"the largest percentage rise in the AC group was in cluster 7"与"endothelial cells, fibroblasts and mesenchymal cells decreased substantially"来描述，但没有任何统计检验、置信区间或配对检验。n=3 的配对比例比较本身效能极低，而且这里还存在一个技术性竞争解释：钙化核心组织更硬、更难解离，不同细胞对解离的耐受度不同，测到的比例差异可能部分来自样本处理而非组织构成。文中没有讨论这一点，也没有用任何独立方法（如免疫组化或原位杂交）交叉验证簇 7 在钙化核心中的空间富集。

### 结论边界

可以支撑的说法：在 3 名患者的颈动脉斑块单细胞数据中，一个同时表达平滑肌与巨噬细胞标记的细胞簇在钙化核心比例更高；该簇高表达 MMP9、SPP1、LGALS3；在 hESC 来源的 VSMC 中敲除 RELA 会降低 TNFα 诱导的 MMP9、BMP2、LGALS3 上升（重复数不足 2）。不能支撑的说法：炎症细胞"加速"钙化；MMP9 被抑制会阻断表型转变；MMP9 在人体中"促进"斑块钙化；该细胞簇是真实的体内过渡态而非双细胞。

### 无法核实（需补充材料）

簇 7 的双细胞概率评估；该簇在组织切片中的原位定位证据；MMP9 抑制或敲低实验（若有则未写入正文）；RELA 的活性或核转位证据；体外实验的钙沉积定量；MESA 中颈动脉影像的任何数据。正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
