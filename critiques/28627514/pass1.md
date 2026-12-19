# miR-128-3p 同时过度激活 Wnt/β-catenin 与 TGFβ 信号赋予非小细胞肺癌化疗耐药相关转移（*Nature Communications*，2017）
证据基础：全文（*Nature Communications*，2017；DOI: 10.1038/ncomms15870）

## 第一遍：研究方法与统计

### 耐药与转移在同一次选择里一起出现，模型本身不能再分这两件事

整个工作由一个模型承载：A549-luc 皮下荷瘤，每轮 CDDP 4 mg kg⁻¹ 腹腔注射、两周内六次，残瘤取出、体外培养约三周、再接种，如此四轮；第三轮出现耐药，第四轮出现"chemoresistance-associated metastases"（Fig. 1a–c）。这个设计的长处是贴近临床的"疗程—间歇—再治疗"节奏，短处是把耐药与转移绑在同一个选择过程里：第四轮细胞同时经历了药物选择与体内传代，二者的贡献无法拆分。全文只用了 A549-luc 一个背景做这条选择链（H520 只用于致瘤性实验），没有第二个细胞系重复"四轮"过程，因此"残余细胞同时获得两种恶性表型"这一核心观察只有一次生物学实现，没有独立的模型重复。

### Fig. 1f 每组两个样本，撑起的是跨四个数量级的"绝对拷贝数"结论

绝对定量的样本分配写在 Methods 里：12 份肿瘤标本中，I、II、III、IV 期各随机取 2 份，另从 234 例队列里取 2 份 IV 期化疗耐药标本，正常肺取与 II 期配对的两份癌旁。于是四个组各 n = 2（癌旁也是 2）。正文给出的区间是正常肺 12–23 copies per pg、早期 64–550、晚期 716–6,572、化疗耐药转移灶 6,133–9,146。用每组两个样本的区间做组间比较，图注却写"Error bars represent mean±s.d. derived from three independent experiments"（三次独立实验），标本数与实验次数的口径在这里混在一起，读者无法判断统计单元是患者还是实验批次。

### 两个队列都按中位数切分，主文没有给多变量模型

153 例队列按中位数分 76/77，中位总生存 19.0 个月对 68.0 个月（log rank P<0.001）；234 例接受 CDDP 一线治疗的队列分 117/117，中位 OS 11.7 对 25.5 个月，中位 PFS 2.7 对 5.7 个月（Fig. 1g、1h）。多变量 Cox 的结果只在 Supplementary Fig. 2d 里，正文只写"was an independent prognostic factor"，没有列出纳入的协变量、HR 与 95% CI。234 例的期别构成为 I 期 27、II 期 65、III 期 52、IV 期 90，晚期占 61%，而中位数切分在高比例晚期队列里会把预后差异部分归因于期别；两队列同出 SYSUCC，是否重叠，正文只说"another independent cohort"，未给去重说明。

### 致瘤性用极限稀释，但每个剂量几只鼠没有写

Methods 写五种剂量 5×10⁶ 至 5×10² 皮下接种"into different female BALB/c nude mice (6–7 weeks of age, 20–24 g)"，结果节据此给出"as few as 5×10² ... cells were able to form detectable tumours, whereas vector-control cells generated visible tumours only when inoculated with more than 5×10⁴"。极限稀释实验的结论强度完全取决于每个剂量点的动物数与观察期，而这两个数字都没有；全文对动物样本量的唯一交代是"At least five nude mice per group were used to ensure the adequate power"，与五剂量梯度不构成对应关系。转移模型用 2×10⁶ 尾静脉注射、每 3 天成像，未写终点判据与处死标准。

### 数十个面板全用双侧 t 检验，全文没有一处多重比较校正

统计段写"Student's t-test (two-tailed) was used to compare statistical significance between two groups"，并声明"Sample size was determined by power analysis to achieve a minimum effect size of 0.5 with a P value of <0.05"、"Variance within each group of data was estimated and was similar between compared groups"。前者没有给出所用软件、检验的效应量与算出的 n；后者没有给出方差齐性检验的方法与结果。全文图注反复出现 *P<0.05、**P<0.01，横跨增殖、克隆形成、Transwell、成球、SP 比例、IC50、WB 灰度等十余类终点，任何一处都没有校正。对一个以"多个独立表型共同指向同一结论"为论证结构的论文，未校正的多重比较会系统性高估一致性。

### 153 例 IHC 的"紧密相关"只给了百分比

Fig. 8 的做法是在 153 例石蜡切片上分别染 miR-128-3p 原位杂交与 β-catenin、SMAD3、Axin1、SFRP2、WIF1、SMURF2、PP1c、E-cadherin、Vimentin、CD34。正文报告的是"63.2% and 62.9% of specimens with high miR-128-3p expression exhibited nuclear/cytoplasmic-localized β-catenin and nuclear-localized SMAD3"，以及低表达组的 72.7%、66.3%，五个靶蛋白为 84.2%、65.8%、68.4%、71.0%、63.1% 与 67.5%、57.1%、64.9%、70.1%、66.2%。这些比例对应的检验统计量（χ² 值、P、OR）在正文中没有出现，评分规则只写"SI score ≥4 as high expression, and ≤3 as low"。其中 57.1% 与 54.5% 这样的比例，与"两组各半"的零假设相距不远，读者无法从百分比判断关联强度。

### 与主结论相反的三组结果被放进了 data not shown

讨论中写，miR-128-3p 过表达"potentiated chemoresistance in several cell lines of colon cancer, pancreas cancer and hepatocellular carcinoma, whereas ... potentiated chemosensitivity in breast cancer and oesophageal cancer cells lines, and ... displayed opposite effects on chemoresistance in different glioma cell lines (data not shown)"；同段还写"several NSCLC cell lines seem to be irresponsive to either miR-128-3p overexpression or its inhibition (data not shown)"。这三处指向的是同一件事：效应方向具有强烈的细胞背景依赖。以"data not shown"处理，等于把最需要被量化的一部分排除在证据之外。

### 无法核实（需补充材料）

四轮 CDDP 选择过程中每轮的成瘤率、给药间隔与残瘤取材量；极限稀释实验各剂量点的动物数与观察期；尾静脉转移模型的终点判据；153 例与 234 例队列的随访时长、事件数、协变量与去重情况；多变量 Cox 的 HR 与 95% CI；Fig. 8 中各比较的 χ² 与 P 值；Fig. 1f 每组两个标本的原始 Ct 与标准曲线参数；"data not shown" 涉及的细胞系与效应量——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
