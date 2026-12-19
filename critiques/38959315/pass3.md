# FRMD3 经 Notch 通路控制乳腺上皮细胞命运决定（Science Advances，年份未标注）
证据基础：全文（Science Advances，年份未标注；DOI: 10.1126/sciadv.adk8958）

## 第三遍：文本、报告规范与可复现性

### 同一篇文章里 Notch 的方向被写成三种
一节的小标题写"FRMD3 inhibits the Notch pathway by down-regulation of Disheveled-2"；Fig 6 的标题写"FRMD3 activates the Notch signaling pathway by down-regulation of Disheveled-2"；正文另有一句"the absence of FRMD3 activates the Notch signaling pathway by increasing the level of Disheveled-2"。三句话两两相反。按全文逻辑（FRMD3 促 Dvl2 降解、Dvl2 抑制 Notch、故 FRMD3 激活 Notch）判断，小标题与那句话属笔误；但这两处恰好落在读者最先扫到的位置，编辑与审稿均未纠，说明校样阶段没有逐句核对。

### 术语与单位
Results 写"keratin markers including casein kinase 14 (CK14)"——CK14 是细胞角蛋白 14，不是酪蛋白激酶 14，括号里的全称错了。USP9x 在 Results 与 Discussion 之间切换成"UPS9x"，Fig 9 图注把 Disheveled-2 拼成"Dishevedled-2"。Fig 1B 的"stage VI"应为 IV。标尺单位至少三处失真：Fig 5B 的类器官球"50 mm"、Fig 4G"200 and 20 mm"、Fig 4M 的整体染色"1 μm"。这些不改变结论，却影响读者对放大倍率的判断，也说明图注没有与图像逐一对照过。

### 图注缺的正是审稿最该要的
Fig 2A 只有一条曲线，没有每组小鼠数、没有 P 值、没有删失标记。多数图注的统计句写成"Data are shown as means ± SD … by unpaired Student's t test"，不写每组 n，也不给精确 P。全文找不到一处置信区间，没有效应量。对一项以"显著"为唯一判据的研究，这使读者无法判断 Fig 8B 那个 ****P<0.00001 背后是几只小鼠。

### 能复现的部分与不能复现的部分
两套测序数据给了登录号：bulk RNA-seq 为 GSE253455，scRNA-seq 为 GSE252083，这是本文处理得最好的一处。缺的是：微阵列原始数据（只在 table S5 给了差异基因表，无 GEO/ArrayExpress 号）、质谱原始文件（907 个互作蛋白仅以文字出现）、流式 FCS 文件、未裁剪的免疫印迹原图，以及任何分析脚本。AlphaFold 结构加 GRAMM 对接只写"selected the docking mode that met our requirements"，没有打分，没有置信度，没有坐标文件。

### 伦理、资助与声明
人体部分给了两个可核对的编号：TMA 由中日友好医院伦理委员会批准，许可号 ZRLW-5；动物经北京大学 Biomedical Ethics Committee 批准，号 BCJB0102。但 TMA 是商业芯片（HBr-Duc140Sur-01），供者来自哪家医院、知情同意由谁取得，正文只写"Informed consent was obtained from participants"，与芯片厂商的关系没有交代。本批判所据文本中未见资助声明、利益冲突声明与作者贡献段落——Science Advances 常规要求这三项，缺失可能来自抽取，无法核实。动物部分只写"根据动物健康、行为与福利预设剔除标准"，随机化与分组盲法均未报告，盲法仅用于 TMA 评分；按 ARRIVE 清单，分配隐藏与样本量依据两项空缺。

### 版本与同行评审状态
所据文本为 PMC 全文 HTML 形态，正文完整，Supplementary Materials 一节只留下"this PDF file includes"的空壳，看不到补充材料目录。文本中没有卷期页码与出版年，因此本批判的年份一律标为"年份未标注"，也未据此推断期刊分区或影响因子。文本内没有评审历史、没有作者回复、没有编辑决定信；Science Advances 是否对该文公开过评审文件，无法从文本判断。是否有预印本、发表后有无更正或撤稿，同样无法核实。可以确认的只有：这是完成排版与编号的正式版本（图 1–9，补充图 S1–S8，表 S1–S5），不是投稿稿。

### 一段值得保留的写法
讨论在讲 Dvl2 与 Wnt 时没有把阴性结果藏起来，而是写明"the specific reason is unclear, but it cannot be ruled out that…"，这种把不确定留在正文的做法在同类文章里并不常见，应当肯定。问题在于它停在了"不清楚"，没有给出可检验的替代解释。

DeepSeek
