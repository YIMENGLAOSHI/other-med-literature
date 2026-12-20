# Ce6 衍生物光动力治疗触发 PANoptosis 并联合 LAG3 阻断增强皮肤鳞癌抗肿瘤免疫（Cell Reports Medicine，2025）
证据基础：全文（结构化纯文本全文；DOI: 10.1016/j.xcrm.2025.102239）

## 第三遍：写作与报告规范、可复现性、伦理与利益冲突

### 报告规范这一项，本批五篇里它做得最好

STAR Methods 结构完整，分实验模型与研究参与者、方法细节、定量与统计分析三段；Key Resources Table 逐条列出抗体货号与 RRID、试剂货号、细胞系 RRID、小鼠品系编号、软件版本与 RRID（GraphPad Prism 10、FlowJo 10.6、Space Ranger、GSEA 等）。这类颗粒度让读者能逐件复购与复核，是细胞报告医学系列的标准动作，作者执行到位。统计段写明了两组用非配对 t、方差不齐用 Welch、多组用方差分析加 Bonferroni，也优于多数同类论文。唯一明显的规范缺口是 ARRIVE：随机化只写了"randomly divided"，没有方法、没有分配隐藏、没有盲法、没有样本量依据、没有排除标准与福利终点的细化说明。

### 数据可得性：四个登记号，但只到项目层级

RNA-seq 与空间转录组数据分别登记为 PRJNA1218275（cSCC 细胞）、PRJNA1217496（小鼠原发与远端瘤）、PRJNA1216158（小鼠全血）、PRJNA1218199（UV 诱导 cSCC 小鼠空间转录组），并声明"未生成定制代码"。这在生物医学论文里属于良好实践。需要说明的是，BioProject 号只到项目层级，读者仍需在 SRA 内自行定位样本；且文中大量非测序数据（Western blot 原图、流式原始 fcs、ELISA 标准曲线）没有存放路径，仅写"可向通讯作者索取"。对一篇图数超过七个主图加七个补充图的论文，原始图像的可得性直接影响读者对条带与门控的独立判断。

### 资助声明是空的

致谢段写"This work was supported by the (no. and ) and (no. and no. )"。这是一句被删空了内容的模板：既无基金名称，也无编号，连括号里的占位符都留在版面上。作者贡献里 X.W.、Q.Z. 与 Chunxiao Li 均标注 funding acquisition，说明确有资助。以 Cell Reports Medicine 的编辑标准，这一处不应通过终校。资助信息之所以重要，不只在合规：光敏剂、抗体与测序均由企业或基金支持时，读者需要据此判断是否存在与结论方向一致的利益关联。

### 伦理：人体无批件号，动物给的是设施许可

人体部分写"Skin biopsy samples were obtained from all patients with the approval of the Research Ethics Committee of Shanghai Skin Disease Hospital and in accordance with the Declaration of Helsinki. Written informed consent was obtained from all participants."——有委员会名称与知情同意，但没有批件编号，也没有说明 28 例患者中哪些签署的是治疗知情、哪些是研究知情。动物部分写"adhered to ethical guidelines established by China's Institutional Animal Care and Use Committee at Tongji University (reference: SYXK (hu) 2020-0002)"。SYXK 是实验动物使用许可证（设施资质），不是动物实验伦理审批号；两者在中国的管理体系中是不同层级的文件。用设施许可证替代伦理批件号，是这类论文中常见但不应被接受的写法。

### 细胞系与试剂的可追溯性

Key Resources 给出了 A431 的 RRID（CVCL_0037）、SCL-1（CVCL_A789）、NIH-3T3（CVCL_0594），XL-50 未给 RRID，来源写中国典型培养物保藏中心。方法另有一句"No further authentication was performed"，即未做 STR 复核。这句自我披露值得肯定，但它同时意味着：四株细胞的身份完全依赖供应方，而 SCL-1 与 XL-50 在文献中的使用频率远低于 A431，误认风险更高。支原体检测写明为阴性，这一点合规。

### 图注与统计报告

七个主图的图注都标注了 n 与重复次数（如"one of three biological replicates; n = 5 fields/group"、"n = 9 ROIs"、"n = 6 mice/control group"），信息密度高，属于加分项。三处需要说明：一是多处写"n ≥ 3 mice/group"，区间式表述让读者无法判断最小样本量；二是免疫组化与 mIHC 的计数单位混用"fields"与"ROIs"，未说明 ROI 如何划定、由谁划定、是否盲法；三是图注统一写"Data are represented as mean ± SEM"，但瘤体积生长曲线这类重复测量数据用 SEM 作误差带会在视觉上压窄不确定性，改用个体曲线或 SD 更合适。正文报出的 P 值只有 0.0416 与 0.0186 两个，其余以星号分级，读者无法核算。

### 术语：同一分子在两套命名体系里来回切换

行文在小鼠符号与人类符号之间不断切换：Cd8/C D8、Pdcd1/PD-1、Cd274/PD-L1、Lag3/LAG3、Lgals3/Galectin-3、Ifng/IFN-γ，同一段里可以出现"LAG3 ligands (MHCII and Lgals3)"这样的混写。转录组数据用小鼠符号（Cd274、Pdcd1lg2、Cxcl1），蛋白与临床部分用人类符号（PD-L1、PD-L2、CXCL1），这在跨物种研究里可以理解，但应统一规则并声明（例如"基因与转录本用小鼠符号斜体，蛋白用人类大写"）。另一处是 cDC2 的定义：图注写 CD11c⁺MHCII⁺CD11b⁺ 为 cDC2、CD11b⁻ 为 cDC1，这一划分在流式上可行，但与文献中常用的 CD11b⁺CD24⁻ 或 XCR1⁺ 体系不完全对应，读者若按自己的门控习惯复核会对不上。

### 生成式人工智能使用声明

声明写"the authors used ChatGPT4o in order to check the grammar and improve the fluency"，并说明作者复核后对内容负责。这是本批五篇里唯一如实披露 AI 使用的一篇，且披露范围（语言润色）与用途相称，符合期刊与出版伦理委员会的要求。与之形成对照的是同批其他论文统一声明"未使用生成式人工智能"，而正文残留的编辑指令与断句恰恰提示存在工具参与。披露本身不构成问题，隐瞒才是。

## 版本与同行评审状态

文本呈现为 Cell Press 的最终排版形态：含 Summary、Highlights、Graphical abstract、STAR Methods、Resource availability、Acknowledgments、Author contributions、Declaration of interests 与生成式 AI 声明，结构与期刊模板一致。可确认的标识是 DOI 10.1016/j.xcrm.2025.102239 与 2025 年的年份标注。全文未见投稿、修回与接收日期，未见审稿人名单；Cell Press 旗下期刊通常不公开评审报告，本文本亦无相关链接，故评审轮次与实质性质疑无法核实。是否为预印本先行发布（如 bioRxiv）无法从文本判断；是否发布过更正、补充材料更新或表达关注同样无法核实。需要特别提示的是：由于资助声明为空、人体伦理批件号缺失、空间转录组参考基因组标注为人类，这三处若在后续版本中被更正，本批判的相关判断应随之调整。引用时请以该 DOI 对应的当前记录版为准。

DeepSeek
