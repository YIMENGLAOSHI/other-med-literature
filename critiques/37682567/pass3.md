# Kallistatin 缺失诱导视网膜色素上皮细胞氧化应激相关上皮-间质转化：年龄相关性黄斑变性的新角色（*Investigative Ophthalmology & Visual Science*，2023）
证据基础：全文（*Investigative Ophthalmology & Visual Science*，2023；DOI: 10.1167/iovs.64.12.15，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 有一处图号指向了另一张图的内容

「Snail Mediates KAL Regulating EMT and Oxidative Stress」一节开头写「We found that KAL loss upregulated Snail expression in primary RPE cells from KAL-knockout rats (Fig. 2E-F)」。而 Figure 2 的图注对 E、F 的描述是「Representative images of primary RPE cells from rats were taken at 16 hours after the transwell assay and at 0 hours and 16 hours after the wound healing assay」，G、H 才是迁移细胞数与迁移率的柱状图；Snail 的 western 条带在 C、D。也就是说，"Snail 升高"这一句所引的图号，实际指向的是 transwell 与划痕的代表性照片。这不是排版小疵：Snail 是全文机制的枢纽分子，它的第一条升高证据被错置到迁移实验的图上，读者按图号核查会找不到对应条带。同一节末尾还有一处同类错位——「KAL overexpression deterred Snail expression of RPE cells in vivo (Figs. 3C, 3D) and vitro (Figs. 3F, 3G)」，这一处是对的，反衬出前一处确属笔误而非体系性差异，但它仍然需要勘误。

### 图注里的物种与正文对不上

Figure 6 描述的是碘酸钠造模后用 KAL 转基因小鼠观察保护效应，结果一节也写「depigmented patches occupied the whole field of view in NaIO3-induced mice」。但 Figure 6 的图注 C 写「Representative full-field H&E-stained images of vertical retinal sections from rats were detected by a bright-field microscope at low magnification」。同一张图的 A、B 是活体小鼠的眼底照与 OCT，C、D 却标成"大鼠"切片。图注末尾又写「Six-month-old C57BL/6J mice were used (n = 3 per group)」，与"rats"自相矛盾。这类物种标注错误直接影响读者对证据的判断：若真有大鼠切片混入，则该图是两套实验的拼合，n=3 的分组需要重新说明；若只是笔误，也应勘误，因为它是本文唯一一个在体救治实验的图。同一篇里 C57BL/6J 还被写成「C57bl/6J」（Figure 3 图注），大小写不统一，虽属细枝，但与上面的物种错标叠加，说明图注没有经过统一的核对。

### 两处实验在方法里根本没有对应段落

正文报告了 Serpina4 mRNA（Figure 1I）、MnSOD mRNA（Supplementary Fig. S5C）以及 TGFβ 对 KAL 转录的调控（Supplementary Figs. S6A–C），讨论里还写「We also confirm that TGFβ negatively regulated the transcription of KAL using the Dual-luciferase reporter gene experiment (Supplementary Fig. S6D)」。但方法部分从「Animals」排到「Statistical Analysis」，十一个小节里没有任何一节描述 RNA 提取、逆转录、qRT-PCR 的引物与内参，也没有双荧光素酶报告的质粒构建、转染比例、荧光素酶检测试剂与归一化方式。si-MnSOD 与 si-Snail 只给了供应商（RiboBio），没有给靶序列、转染浓度与敲低效率验证；腺病毒只给了供应商（OBiO），没有滴度、MOI 与感染复数验证。这些不是细枝末节：敲低效率若不报告，"si-Snail 逆转了表型"就无法排除脱靶或转染毒性；而一个在补充图里承担机制解释的双荧光素酶实验，在方法里连试剂都没有，第三方无法复现。

### 单位、缩写与化学式的书写不统一

「Primary RPE cells」的分离段写「spun in a centrifuge at room temperature for three minutes at 800 rpm/min」——rpm 已含"每分钟"，再缀"/min"在量纲上重复，且离心力应给 ×g 而非 rpm，否则不同转子之间不可比。「0.5 µg/mL DAPI dilution 1:1000 in PBS」把终浓度与稀释比并列，读者无法判断 0.5 µg/mL 是母液还是工作液。碘酸钠在不同位置写作「sodium iodate (SI)」「NaIO3」「SI」，缩写、化学式与简称三种形式混用。Kallistatin 的基因名在讨论里写作 SERPINA4，在结果里写作 Serpina4（大鼠），都没有交代物种命名规范（人类全大写、啮齿类首字母大写），而这一区分在跨物种比较中恰恰重要。讨论中还有「protected against oran injury」（应为 organ）、「APRE19 cell migration」（应为 ARPE19）、「we detected the HIF1α and EVGFA in choroid tissues」（应为 VEGFA）。这些错误单看可读，但 EVGFA 这类拼写会直接妨碍检索与引用。

### 声明性信息几乎全部缺失

正文从讨论直接进入「Supplementary Material」，其后是参考文献，没有资助声明、没有利益冲突声明、没有作者贡献、没有致谢、没有数据可得性说明。动物伦理只有一句「approved by the Ethical Committee of Animal Research of Sun Yat-Sen University in accordance with the ARVO Statement for the Use of Animals in Ophthalmic and Vision Research」，没有批准编号。这在 IOVS 这类要求披露的期刊上属明显缺项。参考文献表只保留标题，没有作者、期刊与年份，且第 6 条与第 11 条标题完全相同（「The impact of oxidative stress and inflammation on Rpe degeneration in non-neovascular Amd」出现两次），说明文献表也存在重复。正文引用 Supplementary Fig. S1 至 S8 与 Supplementary Table S1，但「Supplementary Material」标题之下是空的，抗体清单（Table S1）在文本中不可见，这意味着 western 所用一抗、稀释比与货号这一最基本的可复现信息全部落在文本之外。

### 结论图与结论句之间的关系没有被说明

末段写「In conclusion (Supplementary Fig. S8)」，把一个补充图作为结论的图形载体。这一写法在体例上可接受，但当 S8 不在正文可及范围内时，读者只能从文字反推作者想画的通路图。与之并行的问题是结论句的覆盖面：摘要的 Conclusions 写「KAL knockout rats may be an appropriate animal model for observing spontaneous RPE dysfunction for AMD-like retinopathy」，这是一个关于模型的方法学主张，与同段「KAL may represent a novel therapeutic target for treating dry AMD」这一转化主张并列，两者的证据基础完全不同（前者只需表型，后者需要人体与干预数据），却用同一句"may"收束，读者难以分辨哪一条有本文数据支撑、哪一条只是展望。

### 无法核实（需补充材料）

qRT-PCR 的引物、内参与定量方法（方法部分无此小节）；双荧光素酶报告的质粒、转染与检测条件；si-Snail 与 si-MnSOD 的靶序列与敲低效率；腺病毒滴度、MOI 与感染效率验证；Supplementary Fig. S1–S8 与 Supplementary Table S1 的实际内容；资助、利益冲突与作者贡献声明；动物伦理批准编号；参考文献的作者、期刊与年份。上述在正文与可见材料中均缺失，本批判无法核实。

## 版本与同行评审状态

所据文本是 PMC 正文 HTML 抽取的纯文本，没有出版方 PDF 的页码、卷期页眉与页脚，因此无法从版式确认这是出版方定稿还是接收稿；「Supplementary Material」标题下为空、参考文献只剩标题、正文引文编号全部丢失，都提示转档过程中的信息损减。元数据中没有任何 peer_reviewed 字段，本文是否经同行评审无法据文本确认。正文没有交代 IOVS 采用的评审类型，也没有出现预印本、勘误、更正或版本更新的任何说明。作者贡献与通讯作者信息在文本中完全缺失，因此责任作者与通讯地址无法从所据材料确认。综上，本批判只就已见的文本立论，不对版本与评审状态作进一步推断。

DeepSeek
