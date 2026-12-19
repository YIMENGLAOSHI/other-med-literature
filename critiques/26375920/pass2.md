# ADTRP 启动子常见变异与中国南方汉族早发冠心病相关（*PLoS One*，2015）
证据基础：全文（*PLoS One*，2015；DOI: 10.1371/journal.pone.0137547，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 这项研究没有检验它自己的出发点

`Introduction` 的立论是：作者此前的汉族 GWAS 发现 ADTRP 内含子 1 的 rs6903956 与冠心病相关，风险等位基因伴随 ADTRP 表达下降，因此本研究要"gain further evidence"。但八个位点里没有 rs6903956。

`Discussion` 自己交代了原因："Due to weak LD between rs6903956 and the SNPs genotyped in this work, we could not eliminate the conflict in the present study."。同一段还写：另一项同族群 GWAS 未能重复该位点；日本队列虽然重复了关联，但方向相反——"the minor allele A of rs6903956 was a protective allele, rather than a risk one"。

三件事叠在一起，本文的定位就不成立了。它既不是对 rs6903956 的复制（没测），也不是对该位点功能的验证（弱连锁），而是在同一基因的另一个区域找新的信号。摘要末尾写"Our results provide new evidence supporting the association of ADTRP with the pathogenesis of early-onset CAD"——这句话把一个未经复制的先验结论与一批新的、未经校正的稀疏关联焊接在一起，读者会以为两者互相支持。

### 功能解释全部落在两个没有分型的变异上

`Discussion` 的功能段从一句话开始："Bioinformatic analysis showed that neither of the promoter-locating SNPs studied here was on any transcription factor-binding site."。也就是说，三个"显著"位点本身没有可预测的调控功能。

紧接着推出的机制完全建立在另外两个变异上：rs2056952 与 rs6913633，理由是它们与 block 2"strongly linked"（与 rs7753407 的 D′=1、r²=1 与 D′=0.979、r²=0.901），且分别位于 Nkx-2 与 USF 的结合位点（预测分值 94.1 与 93.0）。这两个变异在本研究里没有测过，其与早发 CAD 的关联也没有在本队列里检验过。

于是整条链是：本队列里三个无功能的位点与早发 CAD 相关 → 数据库里另两个位点与它们强连锁 → 这两个位点在转录因子结合位点上 → USF 参与胰岛素促脂肪生成、Nkx-2 参与 β 细胞功能 → ADTRP 可能参与胰岛素介导的代谢调控。四步里没有一步是在本数据上做的。这不是机制证据，是把公共数据库的注释接到一个新关联上。

### 表达数据与基因型数据在同一批人身上共线

`Results` 关于表达的全部内容是：从 134 例随机抽取者中，rs7753407 的 61 例 AA 基因型者 ADTRP mRNA 低于 73 例 GG/GA 者（P<0.01）；同一批 134 人中有 37 例早发 CAD 与 49 例对照，早发者的表达低于对照（P<0.05）。

两个比较用的是同一批样本，而且第二个比较的组间差异与第一个比较的组间差异必然重叠：早发组富集 AA 基因型，对照组富集 GG/GA。因此"早发 CAD 者表达更低"完全可能只是"AA 基因型者表达更低"的另一种说法。作者没有在病例对照比较中调整基因型，也没有给出两组的基因型分布，无法判断这一步是不是独立的证据。

同一段还有一处规模问题：134 例里 37 例早发加 49 例对照是 86 例，剩余 48 例的身份没有交代。若这 48 例是晚发患者，那么"早发 vs 对照"的比较实际上是从一个含晚发患者的样本里挑出两个子集，选择过程未说明。

### 白细胞里的转录本被当作动脉壁的表达

`Methods` 写"RNA was extracted from peripheral blood cells using TRIzol reagent"。ADTRP 在血管内皮与巨噬细胞中有功能证据（`Discussion` 引了 TFPI 与 PPARγ 两条线），但本文测的是外周血白细胞的总 RNA。

两者不是同一个组织。白细胞中的 ADTRP 表达受血细胞组成（中性粒、淋巴、单核比例）影响，而冠心病患者与对照的白细胞分类计数本就不同；`Methods` 与 `Results` 都没有提到校正白细胞组成，也没有给出分类计数。在这样的前提下，把"病例表达低 0.几个倍数"读成"ADTRP 表达低是 CAD 的危险因素"，跨了两层：一层是组织，一层是细胞组成。

### 横断面设计无法排除反向因果

表达测量与基因分型是在同一时点做的，病例已经患病，且多数已经接受过造影、可能还经历过急性事件。炎症、心肌损伤与神经内分泌激活都会改变白细胞的转录谱。基因型是先天的，不存在反向因果；但"表达低"既可以是原因，也可以是结果。

本文的方向性论断在 `Results` 里写得很直接："These results suggested that decreased expression of ADTRP is a risk factor for CAD"。要支持这句话，需要的是表达在发病之前被测量（前瞻队列或孟德尔随机化），而不是一次横断面抽样。作者手里有一个可用的工具——三个与表达相关的 SNP 可以做孟德尔随机化——但没有用。

### 对照是"因怀疑冠心病而做造影的人"，不是社区对照

`Methods` 的对照定义有两条路径：一条是"CAG to be free of coronary artery stenosis and not younger than 45 (male)/50 (female) years"，另一条是"electrocardiography to be free of myocardial ischemia, not younger than 40 (male)/45 (female) years and without history of CAD/MI symptoms"。

第一条路径的人之所以做造影，是因为临床怀疑冠心病——胸痛、心电图异常或危险因素聚集。这批人作为对照，会系统性地富集"有症状但血管正常"者，而这部分人往往有较高的精神心理与炎症负荷。第二条路径只凭心电图排除，冠脉状态未知，与第一条路径的确定性不在一个层级。两种 ascertainment 混在一个 1572 例的对照池里，比例未给。

样本特征也提示有问题：Table 1 中吸烟者在病例中只占 14.3%（246/1716），在对照中占 8.4%（132/1572）。一个有 1192 名男性、平均首次诊断年龄 64.86 岁的冠心病队列，吸烟率不到 15%，与国内同类队列的常见水平差距很大。"Smoker"的定义（现在吸、曾经吸、还是病历上有记录）在 `Methods` 里没有给，也没有包年数。这个变量的测量误差会直接进入调整模型。

### 早发与晚发的差异被解释成"遗传贡献不同"，但没有做比较

`Discussion` 写"We also analyzed the associations between these SNPs and late-onset CAD, but no positive result was discovered (data not shown). We speculated that such a difference between early and late-onset (or total) CAD resulted from the difference in the contribution of genetic factor to early and late-onset CAD."。

这句推测需要的是早发与晚发的直接对比（基因型×发病年龄的交互项），而不是两套各自与对照比较的 P 值一显著一不显著。在样本量不等、早发组明显更小的情况下，"晚发组没测出"与"晚发组没有关联"无法区分，而这正是作者用来支撑"遗传因素在早发中更重要"的全部依据。数据本身也没有展示。

### 无法核实（需补充材料）

早发与晚发各多少例；rs6903956 在本队列的基因型（若能补测，才能判断与前作的关系）；rs2056952 与 rs6913633 是否可分型、其在本队列的频率；134 例表达样本的完整构成与两组的基因型分布；白细胞分类计数；qRT-PCR 的扩增效率与内参选择依据；吸烟、糖尿病、高血压的采集方式（病历、问卷还是检查）；被排除的服药者数量；对照两条 ascertainment 路径各自的人数。这些决定了"ADTRP 与早发 CAD 相关"能否从一次稀疏的亚组分析升级为可重复的关联，文本均未提供。

DeepSeek
