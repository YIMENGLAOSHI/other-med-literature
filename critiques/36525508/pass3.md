# β-榄香烯诱导的 FBP1 增强肺癌对吉非替尼的敏感性（Thoracic cancer，2023）
证据基础：全文（出版社网页全文；DOI: 10.1111/1759-7714.14750）

## 体例与报告清单

文章按 Introduction、Methods、Results、Discussion 四段式撰写，方法分段细密（生信、细胞培养、qPCR、质粒与转染、CCK-8、克隆形成、流式、Western blot、裸鼠模型、统计），符合该刊原创论著体例。全文未提任何报告规范：动物实验未对照 ARRIVE 条目，体外实验未声明是否遵循细胞实验可重复性建议。缺清单本身不构成错误，但对一篇结论涉及"体内验证"的论文，读者无法快速判断随机化、盲法、样本量、排除标准这四项是做了未写，还是根本没做。

## 数据可得性声明与本文数据不符

声明写"The RNA-Seq data reported in this article have been deposited under the gene expression omnibus (GEO) accession number GSE"，编号止于 GSE 三字，未给完整登录号；更重要的是，本文并未产生 RNA-Seq 数据——所用表达谱是公共数据集 GSE123066 的二次分析。这句声明既无法核验，也与研究实际内容错位。读者若想复核差异基因列表与交集，只能自行下载 GSE123066 并按文中阈值重算，而阈值之外的细节（平台版本、样本纳入、是否标准化）均未给。

## 动物伦理的批准主体

方法段写"All animal operations and procedures were authorized by the Animal Care Committee of Shanghai ZY Department of Laboratory Animals"，该机构是动物的供应方，而非开展实验的作者单位。以供应方的动物管理委员会作为伦理批准主体，在多数期刊的审查标准下不足以成立；文中也未给批准编号、未写实验是否在作者所属机构的动物设施内完成、未写麻醉与安乐死的具体依据（仅提 5% 戊巴比妥处死）、未写人道终点与最大允许瘤径。这些都属于伦理报告的最低项。

## 声明类信息的有无

利益冲突写作者无竞争利益；全文未见资助声明，既无基金名称也无编号，读者无法判断研究是否有企业或药企支持——考虑到所用 β-榄香烯注射液为特定厂家的上市制剂，这一项尤其应当明确。作者贡献段列出了缩写（KCL 构思与行政支持，JL 与 PD 承担细胞与分子实验、数据收集与统计，JS、YWY、WH 参与分子实验），但署名首位为孙静，贡献表未标明谁是第一作者、谁通讯，作者顺序与分工的对应关系无法核实。

## 图注与正文的错位

Figure 6b 的图注写"the growth curve of nude mice in the vector group and FBP1 group"，而正文描述的是肿瘤体积随时间的变化，图注把瘤体积曲线说成了小鼠生长曲线；Figure 1f 的图注写"representative images of the dose-dependent increase in FBP1 expression"，只给代表性条带而未给灰度定量，剂量依赖这一判断因此无法量化复核。Figure 2d 与 Figure 3e、Figure 5f 都报 IC50，图注未说明纵轴是存活率还是抑制率、拟合曲线参数为何，读者无法从图读出数值。

## 文字层面的模板残留

qPCR 方法段写"The 2−ΔΔCt method was used to calculate Gli1 mRNA expression"，而全文研究对象是 FBP1，Gli1 从未出现，属方法学段落从其他稿件沿用的残留。结果部分描述体内实验的那一段，末句写"these data further confirmed the repressive role of FBP1 in gefitinib-resistant NSCLC cells in vitro"，正在讲的是裸鼠，却写 in vitro。同一细胞系在正文中交替写作 PC9/GR 与 PC9/R，β-榄香烯的连字符在标题、正文与图注中不统一。这些是编辑层面的问题，但方法段出现与研究无关的基因名，会直接影响读者对方法可信度的判断。

## 可复现性还缺哪几项

流式未写门控策略与采集事件数；克隆形成未写判定阈值；Western blot 未写曝光条件与灰度归一化；IC50 未写拟合模型；裸鼠实验未写接种细胞数、瘤体积公式、随机化方法与测量是否盲法；各体外实验未写独立重复次数。上述任一项单独看都不致命，合在一起则使"同一实验换人做能否得到同向结果"无法评估。相对可贵的是一些细节反而写得很好：抗体货号、shRNA 序列、引物序列、药物来源与批准文号均列出，这部分的可核性高于同类论文。

## 摘要、图注与结论三处口径不一致

摘要的 Results 写"in vivo experiments further confirmed the enhanced effects of FBP1 on lung cancer cell sensitivity to gefitinib"，而裸鼠实验的两个分组里都没有吉非替尼给药；同一段的 Methods 又写"in vivo experiments were conducted to assess the crucial role of FBP1 in gefitinib-resistant HCC827/GR cells in nude mice"，只提 FBP1 的角色。三句话描述的其实是不同强度的结论，读者读到哪一句，对"体内是否验证了增敏"的印象就不同。结论段再把落点推到"may be a promising target for therapeutic intervention in patients with gefitinib resistance"，从裸鼠成瘤到患者干预，中间没有任何一步在文中被检验。报告层面的问题在于：同一篇文章对同一项实验给出三种强度的描述，且最强的那一种出现在最显眼的位置。

## 篇幅分配与结构冗余

引言用两段铺陈肺癌流行病学、EGFR-TKI 疗效与获得性耐药的时间线，又用一段综述 β-榄香烯的既往机制（p21、EZH2、METTL3），再一段综述 FBP1 在糖尿病、哮喘、乳腺癌中的角色，真正落到"本研究要解决什么"只有一句。讨论则几乎逐段复述结果，对三条最需要解释的观察——胞质 STAT3 不升、IC50 下降幅度未知、β-榄香烯多靶点如何单归因——均未展开。若把引言的疾病背景压缩一半，把腾出的篇幅用于解释这三处，文章的说服力会明显提高。

## 版本与同行评审状态

本文发表于 Thoracic Cancer，2023 年，DOI 为 10.1111/1759-7714.14750，属同行评审期刊论文。审稿轮次、投稿与接收日期、是否另有预印本、发表后是否有更正或撤稿、补充材料是否存在，均无法从本文本核实；文末未见版本号或修订记录。本文数据可得性与利益冲突两项一项残缺一项完整，是否在排版或提交环节被截断，无法判断。

DeepSeek
