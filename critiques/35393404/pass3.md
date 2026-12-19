# TMEM189 负向调控 ULK1 蛋白稳定性与细胞自噬（*Cell Death & Disease*，2022）
证据基础：全文（*Cell Death & Disease*，2022;13:316；DOI: 10.1038/s41419-022-04722-y）

## 第三遍：写作、报告规范与可复现性

### 图注里出现了一个全文不存在的基因名

这是本文最需要作者立刻回答的一处。Fig. 5f 图注写 "The stable shcontrol- or shRNF115-expressing HEK293T cells were cotransfected with indicated plasmids"，Fig. 5h 同样写 "shcontrol- or shRNF115-expressing"；Fig. 6a、6b、6c 写 "The stable shcontrol- or shRNF115-expressing BGC823 cells"，Fig. 6f 写 "The stable shcontrol- or shRNF115-expressing BGC823 cells were injected subcutaneously in BALB/c nude mice (4 × 106 cells/mouse, n = 6)"。RNF115 是另一个 E3 泛素连接酶，全文正文、Methods、结果与讨论都没有再出现这个名字，实际实验用的是 "pLVX-shTMEM189 (shTMEM189)" 与 "pLXV-shRNA control"。也就是说，六个图注与被它们说明的数据指向两个不同的基因。读者无法据此判断 Fig. 6 的成瘤实验究竟敲低了 TMEM189 还是 RNF115，也无法排除这些图注来自另一份稿件的沿用。无论原因是哪一种，这一段在发表状态下是不可引用的。

### 讨论段把"降低"写成了"增强"

Discussion 有一句："Our studies indicate that TMEM189 could impair interaction of ULK1 and TRAF6, abrogate K63-linked polyubiquitylation of ULK1 and self-association, enhance its instability and kinase activities, which resulted in a prominent decline of the levels of phosphorylation of ATG13 at S318."。同一句里先说"增强其不稳定性和激酶活性"，紧接着说"导致 ATG13 S318 磷酸化显著下降"——若激酶活性被增强，磷酸化不应下降；摘要写的是 "decreases its kinase activities"。这一处属方向性笔误，但它出现在机制总结句中，读者若只读讨论会拿到相反结论。

### 图表编号在正文与图注之间错位

Results 写 "Cell viability and colony formation assays demonstrated that knockdown of TMEM189 could arrest the growth of BGC823 cells (Fig. 6b–d)"，而 Fig. 6 图注把 a、b 分给 western blot 与 qRT-PCR，c 才是细胞活力，d 与 e 是克隆形成；Results 后文又写 "As shown in Fig. 6f and g, the tumor size in the shTMEM189 group was smaller"，而图注里 g 与 h 才是"imaged and weighed"，f 是生长曲线。正文与图注的面板字母没有对齐，读者按正文找图会错位一到两格。这类错位在数据本身没有问题时也足以让复现者取错面板。

### 文字层面的粗糙处集中在标题与图注

可数的几处：摘要 "the formation of autophagesome is impaired"（应为 autophagosome）；Fig. 5 标题 "impaires K63-linked ULK1 polyubiquitination"；Methods 上方小节标题 "TMEM189 interacts with ULK1 via its N-terminal" 缺 "domain"；正文 "indicating that TMEM189 maybe antagonistic to the maintenance of ULK1 homeostasisa and kinase activity"（"homeostasisa"、"maybe" 应为 may be）；"Fig. 4a–d))" 多一个右括号；Discussion "Resent document reported that ULK1 inhibits the metastasis of breast cancer cells"（"Resent" 应为 Recent）；"Lauren classiﬁcation (instestinal and diffuse)"（应为 intestinal）。单看每一处都是校对问题，合起来说明终稿未经过一轮整体通读，而其中两处（"autophagesome" 与 "impaires"）恰在标题与摘要位置。

### 方法学信息的分布不利于复现

抗体与主要试剂只指向 "Supplementary Table 1"，siRNA 序列指向 "Supplementary Table 2"，正文不给稀释比与转染浓度；RT-qPCR 一节没有写内参基因（而 Western 定量用 ACTB 与 GAPDH）；CHX 与 EBSS 的时间点在图注里统一写作 "indicated time"，正文也不补；"each experiment was performed in biological triplicate and independently repeated three times" 只出现在细胞活力一节，其他实验的重复次数散落在各图注。对一篇以 Western blot 与 Co-IP 为主要证据的论文，缺原始膜图与统一的分组重复说明，第三方无法判断"三次独立实验"是否来自三次独立培养。

### 动物实验与伦理：批号有了，其余要素缺

"all experimental procedures were approved by the Institutional Authority for Laboratory Animal Care of Peking University (LA2018033)" 是本篇做得较好的一处，批号可查。但缺 ARRIVE 要求的其余项目：样本量依据、随机化方法、盲法（肿瘤测量是否盲读）、人道终点（肿瘤负荷上限）、麻醉与安乐死方式、动物饲养与适应期。裸鼠实验只写 "n = 6"，未说明是否同期接种、是否有动物因肿瘤过大提前处死。

### 数据可得性与补充材料

Data availability 只有一句 "The data can be made available upon reasonable request to the corresponding author"，没有沉积号、没有原始 Western 膜图、没有质粒图谱与测序文件。对以图像定量为核心的论文，"合理请求"这一措辞无法替代原始数据。Supplementary information 仅给出 DOI 链接，正文引用了 Fig. S1–S8 与 Supplementary Table 1–2，编号本身自洽，但 S3b 与 S3c 在正文中被写成 "Figs. S3b and 3c"，缺 S 前缀，读者容易误读为主图 Fig. 3c。

### 资助、贡献与利益冲突

资助为两项国家自然科学基金（31872827 与 91954116），未说明资助方角色。作者贡献写明了谁设计实验、谁做生信、谁提供材料、谁撰写，分工可核；"The manuscript was approved by all authors" 一句也有。利益冲突声明为无。整体上，这一节与数据可得性一节形成对比：前者规范，后者近乎空缺。

### 无法核实（需补充材料）

RNF115 与 TMEM189 在图注中的混用是笔误还是另有实验；Fig. 6 各面板对应的真实敲低基因；原始 Western 膜图与三次独立实验的对应关系；qPCR 内参；CHX 与 EBSS 的具体时间点；裸鼠实验的随机化、盲法与人道终点；ULK1/TRAF6 敲除细胞系的验证；Data availability 中所指的可提供数据清单——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

文本来自出版方 PDF：每页页眉为 "J. Yu et al."，页脚标注 "Cell Death and Disease (2022)13:316"，首页有 "© The Author(s) 2022" 与 "Open" 标识，可确认读到的是期刊排版后的出版版本。文末给出 "Received: 22 August 2021 Revised: 22 February 2022 Accepted: 11 March 2022"，说明经历过至少一轮修回；但元数据中没有 peer_reviewed 记录，也没有随文公开的审稿意见或编辑决定信。期刊的同行评审类型（单盲、双盲或透明评审）在正文中未交代，无法从文本判断。全文未提及预印本、勘误或更正，Supplementary information 仅以 DOI 链接给出；是否存在后续更正无法核实。

DeepSeek
