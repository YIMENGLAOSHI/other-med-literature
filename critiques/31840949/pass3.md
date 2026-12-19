# 食蟹猴急性低压低氧脑损伤模型与两种神经保护甾体的转录组药理学（*Zoological Research*，2020）
证据基础：全文（*Zoological Research*，2020；DOI: 10.24272/j.issn.2095-8137.2020.012，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复核性

### 标题与摘要的动词强度超过数据

标题 "Neuroprotectants attenuate hypobaric hypoxia-induced brain injuries in cynomolgus monkeys" 里的复数 "Neuroprotectants" 指两种化合物，而每种只做了一个剂量；摘要写 "Administration of progesterone (PROG) and steroid neuroprotectant 5α-androst-3β,5,6β-triol (TRIOL) significantly attenuated brain injuries and rescued the transcriptomic changes induced by acute HH"，其中 "rescued" 面对的是 50.67% 与 48.09% 的 SRG 比例，另有三成左右只是部分恢复、近两成完全未恢复。更贴切的表述应是"部分逆转"。摘要还把两药机制写成清晰二分——"PROG enhancing erythropoiesis and TRIOL suppressing glutamate-induced excitotoxicity"——而这两条恰恰是全文证据最弱的两处（前者只有白细胞 mRNA，后者只有转录相关加大鼠钙瞬变），摘要给出的确定性高于正文能支撑的程度。引言段末句 "the former through erythropoiesis and the latter by suppression of glutamate-induced excitotoxity" 中 "excitotoxity" 是拼写错误，且该错误在摘要与引言两处表述中重复出现，说明校对环节没有覆盖到这里。

### 数字格式在同一篇文章里至少有四套写法

P 值上标用连字符代替："ANOVA P<10–3"、"Fisher's exact test P<10–15"、"ANOVA P<10–4"、"P<10-12"——同一符号系统里同时出现短横与减号两种形态。FDR 一律写成 "0.000 0"、"0.000 5"、"0.008 3"，用空格作千分位，这在本刊或许是排版惯例，但在 "FDR=0.026 6" 与 "FDR 0.009 8"（后者连等号都没有）之间仍然不一致。倍数变化的记法混用 "FC=" 与 "F="：同一句里 "VEGFB (F=1.58, FDR=0.000 0)" 与 "FLT1 (FC=2.62, FDR=0.000 0)" 并列，读者无法判断 F 是笔误还是另一个统计量。四位数分组也有两种："1 676 DEGs" 与 "1,800"（后者出现在 195+1,605 的算式痕迹中）、"2 992" 与 "3 864"。这些不是无伤大雅的细节：当一篇文章的核心结论建立在成百上千个阈值判定的基因计数上时，计数写法的随意会直接削弱读者对计数本身的信任。

### 倍数变化的方向靠文字声明，而不在数值里

TRIOL 抑制谷氨酸通路的段落列了 "GRIN2A (FC=1.79, FDR=0.000 0) and GRIN2B (FC=2.23, FDR=0.000 3)"，句子前面说 "Many key genes involved in this process were down-regulated by TRIOL"。数值 1.79 与 2.23 都是正数、都大于 1，方向只能从"down-regulated"三个字读出。若按惯例把下调写成 0.56 或 −1.79，读者一眼可辨；写成 1.79 再靠文字标注方向，在图 4E 那种只画通路的示意里尤其容易读反。同类问题出现在图 4B、4C 的图注："Red and light blue lines denote expression patterns of individual DEGs up- and down-regulated by HH, respectively"——颜色承载方向，正文与图注两套编码，读者必须在两者间来回换算。

### 图注被截断、关键参数藏在图注里

Figure 1 的第一条图注在抽取文本中止于 "Blood drop and brain icons indicate altitudes and"，句子没有写完；对一个描述整个实验流程（A）与给药方案（B、C）的主图而言，这条图注承担的信息量最大，残缺直接影响复现。反过来，钙成像最关键的参数——"Glutamate stimulation was added at the fiftieth second in the experiment"——只出现在 Figure 4F 的图注，正文的时间过程描述里没有复述，而这一句决定了读者能否判断"50 s 内钙升高"属生理性还是灌注伪迹。Figure 2C 的图注写 "UP and DOWN indicate exact number of up- or down-regulated DEGs by HH in each module"，但三个模块各自的 UP/DOWN 具体数字在正文中一个也没给出，只在图里。

### 声称遵循 ARRIVE，但清单上多项未落实

正文写 "The experimental protocols were approved by the Ethics Committee of Zhongshan School of Medicine, Sun Yat-Sen University according to the ARRIVE (Animal Research: Reporting of In Vivo Experiments) guidelines"。对照 ARRIVE 的必报条目，缺的是：样本量决定的依据（为何是 6）、随机化的实施方式、结局评价的盲法范围（只有行为与 TEM 声明了盲法，Nissl 计数与脑含水量没有）、人道终点与实验中途死亡/剔除的完整记录、单笼饲养的理由（"Monkeys were singly housed in cages" 只陈述事实，未给依据，而单笼饲养对灵长类是社会福利层面的重要变量，也可能影响行为评分与应激相关转录本）、以及动物跨省运输（广东肇庆至重庆）对基线状态的影响。伦理批件出自广州的机构，实验在重庆的第三军医大学完成，这一监管对应关系文中没有一句交代。

### 统计报告只有 P 值，没有效应量与不确定性

全篇找不到一处置信区间、效应量、或精确的检验统计量（个别地方给了 F 值，如 "F=1.58"）。给药组与 HH 组之间的行为评分差、含水量差、变性神经元比例差，全部以"均值±SD 加一个不等式 P<0.05 或 P<0.01"呈现。对于 n=6 的灵长类研究，读者最需要知道的是差值的可信区间有多宽——尤其是 0.55 个百分点的含水量差。缺这一层，任何后续的样本量估算与效应量合并（meta 分析）都无法使用本文数据。多重比较的处理也只写 "with Dunnett's post-hoc test"，未说明比较族包含哪些终点。

### 值得肯定的部分：数据与贡献声明完整

在一个批评为主的三遍里应当指出，本文在可复核性上的基础设施是完整的：测序数据同时存入 NCBI（"PRJNA431946"）与 CNGBdb（"CNP0000293"），DEG 列表承诺放在补充表 S3、S4，作者贡献逐人逐项列出（谁设计、谁做转录组分析、谁在低压舱复现动物模型、谁提供 TRIOL 与制剂），利益冲突明确声明无，致谢具体。方法段的软件版本与参数（Hisat2 v2.0.4、DESeq2 v1.10.1、edgeR v3.12.1、Cuffdiff v2.2.1、WGCNA v1.51、R v3.2.3、MEDissThres=0.25）给得比同类文章细，基因注释来源甚至逐条列出 GigaDB 的 ftp 路径。这些做法让"若补充材料可得，本文大部分分析可被独立重跑"成为可能。问题集中在从分析到结论的那一步，而不是分析本身不可复现。

### 讨论没有列局限清单

作者在末段承认了两项局限（约 2 500 万年的进化距离、未采集动脉血压与血气），都属于"对外推的谨慎"，而设计层面的局限——批次与分组共线、无溶媒对照、单剂量、n=6 的检验力、单笼饲养、反复复氧的暴露节律——一条都没有进入讨论。讨论的重心是把转录组结果逐一接到已有文献上（VDR 与 NF-κB、HIF-1 与 TLR、neutrophil elastase 与血管源性水肿），读起来更像机制综述，而不是对本研究证据边界的自我评估。对一篇以"建立非人灵长类模型"为核心贡献的论文，模型本身的效度边界（哪些人类 HACE 特征被复现、哪些没有）本应是讨论的主线，却被放在了结尾两句。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，不是出版方的 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法从版式特征判断所见是出版方定稿还是接收后未排版的稿件。正文未交代该刊采用何种同行评审模式（开放评审、单盲或双盲），也未提供评审历史、审稿意见或作者回复，故评审强度无法核实。文中未见预印本声明、勘误（erratum/corrigendum）或版本更新说明，检索范围内也无法确认是否存在后续更正，此项同样无法核实。可以确认的是：文章带有完整的作者贡献、利益冲突与数据可得性声明，符合正式发表版本的常规构成。上述判断仅就所见文本而言，不构成对该刊流程的推断。

DeepSeek
