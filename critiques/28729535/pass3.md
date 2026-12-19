# PLD1 通过抑制 ADAM10 介导的 N-cadherin 剪切促进树突棘发育（*Scientific Reports*，2017）
证据基础：全文（*Scientific Reports*，2017；DOI: 10.1038/s41598-017-06121-2）

## 第三遍：写作、报告规范与可复现性

### 讨论引用的图号与它描述的实验对不上

讨论写 "We found that knocking down PLD1 decreased the membrane level of N-cadherin (Fig. 2C), but increased the level of N-cadherin CTF1 (Fig. 4C)." 按图注，Fig. 2C 是 VU 0155069 处理的表面生物素化结果，PLD1 敲低的结果在 Fig. 2E；Fig. 4C 是 VU 0155069 对 CTF1 的影响，敲低的结果在 Fig. 4E。两句同时把抑制剂实验的图号安在"敲低"这一动作上，读者若按图号回查，看到的证据类型与文字所述并不一致。这类错位在全文出现两处，且都落在机制链条的收口段，不是无关笔误；校样阶段一次交叉核对即可发现。同样的含混也出现在作者用一句话概括两种干预的段落里，读者很难分清哪半句对应哪一张图。这类不一致在数据可核验的论文里通常会在排版阶段被清理，本文留到了终稿。

### 试剂与抗体只写到厂商

抗体清单里，一抗写 "rabbit polyclonal anti-PLD1 (Cell Signaling Technology)"、"mouse monoclonal anti-N-cadherin 3B9 (Invitrogen)"、"rabbit monoclonal anti-ADAM10 (Abcam)"，多数没有货号与稀释比；转染试剂、siRNA 与慢病毒只写到 "purchased from Shanghai Genechem"，同样无目录号。PLD1 抗体的特异性在本文没有用敲低样品做阴性验证，而它是 Fig. 1B 与 Fig. 2E 两处结论的唯一读数工具。方法学写作中，抗体货号与验证图属于最低限度的可复现信息，此处两项皆缺，后来者若要重复生物素化实验，只能凭厂商与克隆名猜测批次。另有一处更实际的缺口：慢病毒与 siRNA 的生产批号未记录，不同批次的敲低效率可能相差数倍，而 Fig. 1B 只给了一张印迹。抗体与试剂的可追溯性因此停在"厂商可信"这一层，仓库中亦无原始成像文件可供核对。

### 拼写、时态与"首次"表述

引言出现 "neuronal morphorgenesis" 与 "learning and memroy"，前者应为 morphogenesis，后者应为 memory。讨论写 "Our work first time identifies a positive role of PLD1 in the dendritic spine development"，"first time" 作状语属口语化表达；更重要的是"首次"需要文献排他性论证，而作者自己在引言里已引用 PLD1 参与神经突起生长与苔藓纤维发芽的多篇工作，两者距离并不远。页脚反复出现 "SCIENtIFIC Reports" 的大小写混排，属排版层面的疏漏，但同一页内出现三种写法会让引用时的期刊名核对变得困难。正文另有多处并列结构失衡，例如把肺动脉栓塞与卒中并列为 PLD1 的已知功能时，未给出对应的机制或文献，读者只能接受一个未经展开的断言。这些文字问题本身不改变结论，但会削弱审稿人与读者对数字精确性的信任。

### 统计报告只给星号，不给精确值与区间

全文的显著性一律以星号呈现："**p < 0.01, ***p < 0.001 compared with Vector, ###p < 0.001 compared with PLD1"，没有任何一处给出精确 P 值、自由度、检验统计量或效应量，也没有置信区间。"All data are presented as mean ± SEM" 与形态学部分的归一化处理并列，使读者无法从图上反推原始尺度。样本量以细胞数报告、误差棒为 SEM，这两项合在一起会让图中差异的视觉幅度系统性偏大，而图注未提示这一点。GS 时代提倡的"报告精确 P 值与效应量"在这里一项也未落实。更值得注意的是，Fig. 1A 与 Fig. 3A 的 n 分别是 16 与 15、16 与 14，作者未说明同批实验的细胞数为何变化，这通常提示部分细胞因形态不合格被剔除，而剔除标准从未报告。这些都属于报告中"应当给出而未给出"的项目，不是数据本身的缺陷。

### 数据可得性只有一句"向作者索取"

Data Availability Statement 全文为 "The datasets generated during and/or analysed during the current study are available from the corresponding author on reasonable request." 没有原始图像、没有免疫印迹未裁剪扫描件、没有定量表格，也没有任何公共仓储的编号。对于一篇结论完全建立在代表性图像与灰度定量上的论文，"合理索取"实际上无法核验：读者连 Fig. 4 各浓度组的泳道数都无法确认，更不用说判断某条带是否被裁切过。该刊同期论文已普遍要求源数据表，此处属于明显缺口。此外，Methods 关于共沉淀只写 "Protein extracts from transfected N2a cells were prepared as for Western blots"，未给裂解缓冲液配方、抗体用量与洗脱条件，这部分的可重复性因此难以评估，读者也无法判断阴性结果是否来自洗涤不充分。

### 动物伦理与报告条目

伦理表述为 "All animal studies were approved by the Animal Center of the Peking University Health Science Center, and the experiments were carried out in accordance with the relevant guidelines, including any relevant details"，其中 "including any relevant details" 是一个未展开的占位式从句，实际上没有交代任何细节。全文没有随机化、分组隐藏、盲法计数、样本量依据、排除标准与安乐死标准的任何描述。树突棘计数由人工在 Image Pro Plus 中完成，是否盲法直接决定这一终点的可信度，而文中未提；按 ARRIVE 的条目逐项对照，本文可判定为"未报告"的项远多于"已报告"的项。另一个常被忽略的条目是动物来源与微生物监测：本文只写到品系与日龄，未说明饲养设施、笼具密度与健康监测，而原代培养的污染会直接影响形态学读数。这类信息缺失的代价是重复实验的成本被显著低估。

### 结构完整但补充材料缺失

正文六张图，其中 Fig. 6 是工作模型示意图而非实验数据，因此实际数据图五张，承载了从形态学到生化再到共沉淀的全部论证，平均每张图要承担两到三个独立结论。参考文献 67 条，格式统一、DOI 齐全，是全文完成度最高的部分。正文没有 Supplementary 章节，也没有列出任何补充图表，所有"代表性图像"背后的重复次数只能从图注的 "n = 3" 推断。所据文本为 PDF 抽取形态，图注与正文交错、页脚混入正文流，个别数字（如 "12,000 × g"）与文字粘连，这些都属于抽取层面的失真，不影响判断但增加了核对成本。

### 无法核实（需补充材料）

Fig. 2C/2E 与 Fig. 4C/4E 的图号错位究竟是排版错误还是文字错误；抗体货号、稀释比与 PLD1 抗体的敲低验证；免疫印迹未裁剪原图与各泳道定量表；随机化、盲法与样本量依据；"first time" 所依据的文献检索范围；图 6 模型是否有对应的定量支持——以上均无法从所据文本核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，因此本批判不把"已经同行评审"当作事实。所据文本是出版方 PDF 的纯文本抽取：含收稿、接受与在线发表日期（"Received: 21 February 2017"、"Accepted: 6 June 2017"、"Published online: 20 July 2017"），含 Author Contributions、Competing Interests、Acknowledgements 与开放获取声明，结构上是最终发表版而非投稿手稿。文本内没有任何评审人姓名、评审报告链接或 "Peer review information" 小节；该刊 2017 年的体例通常不公开评审报告，因此无法据此判断评审是否发生、由几人完成、是否有统计审稿人参与。全文未提及预印本、勘误（corrigendum/erratum）或版本更新，也无法确认是否存在未被本文引用的更正记录。作者贡献写 "L.D.L. and G.L. designed, performed experiments and analyzed results. Y.W. directed the project."，通讯作者为 Y.W.。

DeepSeek
