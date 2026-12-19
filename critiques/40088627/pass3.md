# VIPAS39 通过外泌体排出 ACSL4 赋予上皮性卵巢癌铁死亡抗性（*EBioMedicine*，2025）
证据基础：全文（*EBioMedicine*，2025；DOI: 10.1016/j.ebiom.2025.105646）

## 第三遍：写作、报告规范与可复现性

### 没有 ARRIVE 声明，动物实验的关键条目散落在两段近似的文字里

Methods 的 CDX 段与 PDX 段几乎是同一段话的复制：关于"5×10⁷ copies of gene targeting shRNA lentivirus or scramble shRNA lentivirus was injected into the tumour""Tumour growth was monitored every three days for a total duration of 27 days after the treatment""Tumour volume = longest diameter × (shortest diameter)2 × 1/2"这几句，两段逐字相同。重复本身是编辑问题，更实质的是它掩盖了本该分列的信息：CDX 用 BALB/c 裸鼠、PDX 先经 NOD-SCID 再转裸鼠，两种免疫背景不同，却被同一套文字描述。全文没有 ARRIVE 清单，也没有任何一处说明动物数量估算依据、纳入排除、福利终点、麻醉与安乐死方式、饲养密度。以 2025 年 EBioMedicine 的投稿要求衡量，这是一处明确的报告缺口。

### 图注承担了统计说明的功能，但承担得不完整

Methods 写"Statistical analysis details were indicated in figures or figure legends"，等于把检验方法的责任交给图注。实际上只有部分图注履行了这一职责：Fig. 1b–f、Fig. 2k、Fig. 3h–i、Fig. 5i–j、Fig. 6a、6d、6g、6j 都注明了 n＝3 与 t 检验；而 Fig. 2d、2e、2f、2i、2j 这五个最关键的 Western blot 面板既无 n、也无灰度定量说明；Fig. 4d 的 693 蛋白热图没有说重复数，只在正文给出相关系数 0.814 与 0.910；Fig. 5a–d（co-IP、PLA、MST、pulldown）四个面板合计只有一句"MST 的 Kd 为 1.62 μM"，其余三格连重复次数都没有。对一篇论证"直接结合"的论文，这四格恰恰是核心，却成了统计信息最稀薄的地方。

### 两份数据可得性声明，互不覆盖

Methods 末尾的"Data availability"写：质谱原始文件与搜索结果已存入 ProteomeXchange（经 iProX），编号 PXD055446 与 IPX0009515000。文末的"Data sharing statement"则写：支持结论的数据与材料"are included in the Supplementary Material files and also available from the corresponding authors on request"。这是两句不同的话，覆盖的对象也不同：前者只涵盖蛋白质组，后者是一个笼统承诺。两者都没有覆盖图表的源数据、图像原始文件（Western blot 全膜、共聚焦原始栈、活细胞延时序列）、以及任何分析脚本。补充材料清单里确实有"Western Blots""Reagent Validation""Time-lapse Imaging"三项，这在同类论文中属于较好的实践；但延时影像只给了两段视频（对照组与 AA 处理组），没有给出"爆发"事件的判定脚本或逐细胞计数表，Fig. 3h–i 的爆发率因此无法被第三方从原始数据重算。

### 关键实验参数缺失，瞬时转染一段几乎是空白

可复现性做得好的部分应当肯定：绝大多数抗体给出货号与 RRID（ACSL4 ab155282/AB_2714020、VIPAS39 20771-1-AP/AB_10695764 等），化合物给出品牌与货号，质粒给出 Addgene 编号（pLX304 25890、pLKO.1 8453、psPAX2 12260、pMD2.G 12259），shRNA 与 qPCR 引物序列放在 Table S3，慢病毒 MOI 20、筛选浓度（杀稻瘟菌素 10 μg/ml、嘌呤霉素 1 μg/ml）都写明。缺的是瞬时转染：Flag-ACSL4 与各 HA 标签候选蛋白的转染试剂、质粒用量、细胞密度全部未写，而 co-IP、PLA、GST pulldown 的结论全部依赖这些瞬时转染。此外，"Grey value analysis"只出现在图注里，Methods 没有说明用何种软件、如何选取泳道框、如何以 GAPDH 或 β-tubulin 归一化，也没有说明是否在盲态下取框。

### 活细胞成像的判读规则没有定义

Methods 写"an imaging frequency of 2 s with each region observed for a duration of 5 min"，即每视野 150 帧；Fig. 3h、3i 的核心读数叫"burst rate"，但全文没有定义什么算一次 burst——是 CD63-pHuji 荧光的单帧跃升、连续多帧超过阈值，还是与细胞膜事件在时间上共定位？阈值是多少？两段补充视频固然提供了直观印象，但计数规则不写明，30 个细胞／组的数字就无法复核。哪 30 个细胞被选中（随机视野、还是"能看到事件的视野"）也未交代；若取景本身偏向"有事件"的细胞，爆发率会被系统性高估。

### 结构与标题：两个小节讲同一件事

Results 的第二小节标题是"The reduction of ACSL4 protein levels in ferroptosis-resistant EOC cells"，第三小节标题是"The secretion of ACSL4 from ferroptosis-resistant cells via exosomes"，两者在内容上连续（前者收在"medium 中 ACSL4 增多"，后者接外泌体分离与活细胞成像），但标题几乎同义，读者容易误以为第二小节已经证明了外泌体途径。摘要的四段没有 Background/Methods/Results/Conclusions 的显式标签，第三段以"In this study, we found that..."开头承担结果，第四段一句话收束，结构上可读但不符合结构化摘要的惯例。题目用"confers"这一强因果动词，而正文提供的是敲低—回补的功能证据，缺少"过表达即获得抗性"的反向验证（Fig. S4i–j 只在补充材料中给出，且未进入正文论证）。

### 伦理与人体材料的表述偏薄

Ethics 节给出：北京大学第三医院医学科学研究伦理委员会批号 IRB00006761-M2019471，动物实验批号 LA2018256，"Informed consent was obtained from all patients"。对本文的研究内容而言，还需要说明的是：手术切除标本用于原代细胞培养与 PDX 种植是否在同意书范围内、PDX 患者是否另行知情、标本去标识化的方式、以及 2＋4 例患者的入组标准（"clinically challenging EOC"是临床判断，不是可复核的纳排标准）。这些都属于可以用两三句话补齐、但不补就无法判断样本合法性与代表性的内容。资助方角色写得清楚（"Funders did not have any role..."），利益冲突为无，作者贡献按构思、实验、生物信息、取材、写作、监督分列，并写明"YJ, WY, and ML had accessed and verified the underlying data"，这一点值得肯定。

### 无法核实（需补充材料）

本文所据文本没有作者单位列表，只有伦理节提到人体标本取自北京大学第三医院妇产科，因此作者署名单位与院系归属无法从文本本身核对。其余无法核实项包括：瞬时转染方法与质粒用量；各 Western blot 的重复数与灰度分析流程；外泌体的颗粒数与上样归一化；burst 的判定阈值与选细胞规则；PDX 患者的纳排标准与知情范围；体内实验的肿瘤体积原始数值、瘤重、毒性指标；VIPAS39 的表达谱数据与其抗体在 IHC 中的特异性验证。以上均未在正文或可见补充材料中提供。

## 版本与同行评审状态

本批次元数据没有 peer_reviewed 字段，无法据此判断本文是否经过同行评审。所据文本为 Europe PMC/PMC 的 JATS XML 全文，包含 Methods 全节、图注、Contributors、Data sharing statement、Declaration of interests 与致谢资助段，结构上接近出版方版本；但文中未出现版本号或收稿/接收日期，无法确认其为最终版而非接收稿。期刊未在正文中说明其同行评审模式（开放评审、单盲或双盲），也没有随文发布的评审报告。全文未见预印本、勘误或更正声明；参考文献表在抽取文本中为空，因此也无法通过引文判断是否存在后续更正。凡不能确认者，均记为无法核实。

DeepSeek
