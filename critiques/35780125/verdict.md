# 抑制 LIN28B 通过解除翻译抑制使细胞对 p53 恢复性 PPI 治疗敏感（*Oncogenesis*，2022）
证据基础：全文（*Oncogenesis*，2022；DOI: 10.1038/s41389-022-00412-8，PMC 正文 HTML）

## 结论汇总

**三条核心问题**

1. **"竞争"只有一方的结合位点被定位（第二遍发现，最要害）**：截短实验给出 "both 1–70 and 71–140 bp regions were sufficient to interact with LIN28B (Fig. 4E)"，而 RPL26 在 TP53 5′UTR 上的结合区从未被定位——无截短、无突变、无交联位点。竞争模型的最低条件是两者结合区重叠，本文只有"LIN28B 敲低后 RPL26 免疫沉淀下来的 TP53 mRNA 增多"这一条间接证据（Fig. 5B–C），它与竞争相容，也与"LIN28B 结合后改变 5′UTR 结构使 RPL26 无法接近"相容。加之缺多聚核糖体分级，而 RPL26 的已知机制正是促进 TP53 mRNA 进入重多聚核糖体（作者自己写 "enhances the association of TP53 mRNA with heavy polysomes"），"translational repression" 目前只是相容解释而非被证明的机制。

2. **统计只用一种检验，关键定量只有"代表性图像"（第一遍发现，最要害）**："Statistical analysis" 全节为 "Unpaired t-tests were used to generate two-tailed p values and p < 0.05 indicated statistical significance."，却同时用于五个基因的 qPCR（Fig. 1A，未做多重比较校正）、剂量—反应与 IC50 比较（Fig. 6B–6H），以及细胞系层面的相关性（Fig. 2C 的 "n = 29"）。后两类尤其站不住：相关分析必须给 r 与置信区间，正文只有 "we observed a negative correlation"，IP 50 只有数值对比而无置信区间与拟合模型。与之并行的是蛋白印迹：p53、MDM2/MDM4、RPL26、剪切型 caspase-3 的核心结论全部来自 "Representative western blots... from three independent experiments"，除 Fig. 5E 外没有任何灰度定量，"significantly increased p53 protein levels" 中的 "significantly" 没有对应统计。

3. **转化落点缺两项关键支撑：分层性能与动物实验合规（第二遍与第三遍发现，重要）**：文章要把 LIN28B 做成 p53–MDM2 PPI 的分层标志物，却没有给出任何截断值、灵敏度、特异度，也没有给出四个相关性面板的样本量；Fig. 6A 用公共数据显示 Nutlin3a 与 RG7388 会下调 LIN28B，与前半部分"LIN28B 抑制 p53 翻译"合起来构成双负反馈环，而文章仍按单向处理，未讨论环对"静态标志物"的稀释。同时，Fig. 2D 使用了 "xenograft tumors"，全文却没有任何动物伦理批件、动物数量、接种细胞数与终点说明。

**可信度评级与判断**

评级：**中**。判断：**有条件可引用**。如需引用，只能这样写：**"该研究在卵巢癌、眼黑色素瘤等细胞系中报告，LIN28B 敲低可提高 p53 蛋白与 BAX、GADD45、CDKN1A 表达而不改变 TP53 mRNA 水平，p53 缺失可阻断 LIN28B 敲低在喜树碱处理下带来的凋亡增加；LIN28B 敲低后 RPL26 免疫沉淀回收的 TP53 5′UTR 片段增多、过表达后减少，5′UTR 荧光素酶报告显示 LIN28B 可削弱 RPL26 的增强作用；在 LOXI 等细胞中 LIN28B 敲低降低 Nutlin3a 的 IC50。该文的统计仅用非配对 t 检验且未做多重比较校正，相关分析未给相关系数，蛋白印迹结论依赖代表性图像，RPL26 结合位点未定位、未做多聚核糖体分级，异种移植实验无伦理声明，故只可引用'LIN28B 抑制 p53 翻译并影响 p53–MDM2 抑制剂敏感性'这一表型层面的观察，不可引用'LIN28B 与 RPL26 竞争同一位点'或'LIN28B 是可直接用于分层的生物标志物'这类机制与转化结论。"**

理由：本文的实验骨架相当完整。它按顺序排除了几条替代解释：TP53 mRNA 水平与衰减率不变（Fig. 2F、2G，放线菌素 D 时间序列）、MDM2/MDM4 蛋白不变且 MDM4 双 siRNA 敲低不影响已受 LIN28B 调控的 p53（Fig. 2E、Supplementary Fig. 4）、CHX 追踪显示 p53 半衰期不变（Fig. 3A–C）、35S 脉冲标记显示新合成 p53 变化（Fig. 3D）、单用 let-7b 模拟物不改变 p53（Supplementary Fig. 5C）。这一串排除是本文最有价值的部分，它把"转录后、非降解、翻译层面"这三个限定词落到了实验上。抢救实验也做了方向性验证："overexpression of LIN28B blocked the enhancing effect of RPL26 on luciferase activity"（Fig. 5D）。扣分集中在四处。第一处是机制证明的完整性：竞争未被直接证明，RPL26 位点空白，多聚核糖体分层缺失，let-7 排除只用了一个家族成员、拮抗剂浓度还写成"显著高于 IC50"而不给数值。第二处是定量：一种检验打天下，相关性无 r，IC50 无置信区间，蛋白印迹无灰度统计，SEM 的选择未说明，caspase-3/7 只重复两次。第三处是转化论证：标志物性能指标全缺，且公共数据里的"PPI 下调 LIN28B"提示存在反馈环，文章未处理。第四处是规范：异种移植瘤无伦理声明，数据可得性写成 "may be requested from the authors"，RNA-IP 用的 LIN28B 抗体无货号（Western 用的却是 #11965），三套 sgRNA 未说明用途，Siremadin/Siremadlin 三处拼法不一，"multifaced"、"negligeable" 等拼写错误散见摘要与讨论。

**无法核实清单**

- RPL26 在 TP53 5′UTR 上的具体结合位点，及两个 GGAG 与该位点的相对位置；
- 是否做过多聚核糖体分级或 RNA 原位构象实验；
- 29 株细胞系相关分析的 r、P、拟合斜率与新老两批蛋白印迹的一致性；
- Fig. 6B–6F 四个相关性面板的细胞系数目与统计量；
- 各 IC50 的拟合模型、浓度点数与置信区间；
- 蛋白印迹的灰度定量与三次重复的离散度；
- caspase-3/7 实验为何只有两次重复；
- let-7 家族其他成员在 LIN28B 敲低后的成熟水平，以及 HY-100692 的实际使用浓度；
- RNA-IP 所用 LIN28B 与 RPL26 抗体的货号与克隆；
- 异种移植实验的伦理批件号、小鼠只数、接种细胞数与观察终点；
- 三套 sgRNA 分别用于哪一株细胞、敲除是否经基因型验证；
- Supplementary Table 1 中各细胞系的 p53 状态。

**最关键的三条修改建议**

1. 把竞争做实：定位 RPL26 在 TP53 5′UTR 上的结合区（截短与突变体、或交联位点测序），并做纯化蛋白在同一段 RNA 上的结合竞争与亲和力测定；补多聚核糖体分级，显示 LIN28B 是否改变 TP53 mRNA 在轻/重多聚核糖体间的分布。若这两项无法完成，摘要与标题中的 "competing with RPL26" 应改为 "suppresses RPL26-dependent translation"，并删去"同一结合区"的暗示。
2. 补齐统计与定量：为相关分析给出 r、95% 置信区间与样本量，为 IC50 给出拟合模型与置信区间，为每个蛋白印迹给出三次重复的灰度定量与统计；五个基因的 qPCR 做多重比较校正；全篇统一误差棒为 SD 或统一为 SEM 并说明理由；caspase-3/7 补到三次独立重复。此外应做 RPL26 敲低与 LIN28B 敲低的双因素实验，为"经由 RPL26"提供遗传学证据。
3. 处理转化落点与合规：给出 LIN28B 作为分层标志物的截断值、灵敏度与特异度（或明确声明目前仅为细胞系层面的相关性，尚不可作为标志物）；讨论 Fig. 6A 所示"PPI 下调 LIN28B"与本文机制构成反馈环的后果；补动物伦理批件与异种移植的完整方法；把数据可得性改为源数据表或图像原始文件的公开存放；补全 RNA-IP 抗体货号、三套 sgRNA 的用途与基因型验证，并统一 Siremadlin、Nutlin-3a、MI-773 的写法。

DeepSeek
