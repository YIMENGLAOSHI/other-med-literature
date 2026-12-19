# 氨苯砜保护高脂饮食诱导 LDL 氧化下的脑微血管完整性（*Cell Death & Disease*，2018）
证据基础：全文（*Cell Death & Disease*，2018；DOI: 10.1038/s41419-018-0739-y）

## 第三遍：写作、报告规范与可复现性

### 摘要与结果对 claudin-5 给出了相反的结论

摘要写 "DDS protected tight junction proteins: ZO-1 (p < 0.001), occludin (p < 0.01), claudin-5 (p < 0.05) of microvascular endothelial cells in vivo and in vitro"，把三个蛋白一并列为受保护对象；正文却写 "DDS restored the levels of tight junction proteins: ZO-1 (p = 0.0003), occludin (p = 0.0069), but not claudin-5 (p = 0.4373)"。也就是说，体内实验里 claudin-5 没有被恢复，而摘要用一个"in vivo and in vitro"的合并表述把这个差异抹掉了。摘要的 p < 0.05 很可能来自体外 Fig. 3g，但读者按摘要引用时不会知道体内是阴性。这是全文最容易被误引的一处。按规范的写法，摘要应分别陈述体内与体外，或至少注明"其中 claudin-5 仅在体外恢复"；现在这种合并句式把一个阴性结果改写成了阳性，读者即使回到正文也很难在第一时间发现落差。更正这一处不需要新数据，只需把摘要拆成体内、体外两句话。

### 结果小节按"Result 1"到"Result 6"编号，与图的编号各行其是

正文用 "Result 1: DDS protects brain microvascular integrity in mice with HFD" 这样的标题分节，一直排到 Result 6，而图号是 Fig. 1 到 Fig. 7，两者并不对应：Result 2 横跨 Fig. 2 的十五个面板，Result 3 又同时覆盖体内与体外。读者若想按"结果—图"建立索引，需要自己在两套编号之间来回映射。该刊同期论文通常用陈述式小标题而非编号式小节，这种写法本身也提示稿件在体例上未充分适配期刊格式。编号式小节的另一个副作用是遮挡了逻辑：Result 4 与 Result 5 讨论的是同一批共定位实验的不同侧面，分开编号后读者不易看出它们是同一设计的重复呈现。

### 统计报告在精确与粗略之间来回摆动

有的地方精确到四位小数（"p = 0.0003"、"p = 0.0069"、"p = 0.4373"），有的地方只给星号（"*p < 0.05, **p < 0.01, ***p < 0.001"），还有的地方给出 "p = 0.2039" 这样的四位数却未说明比较的是哪两组。Methods 的统计段写 "All experiments were performed in duplicate and repeated at least three times"，"duplicate" 与"至少三次"并列，读者无法判断 n 是两次、三次还是更多；同一段又写 "At least two investigators finished and analyzed every experimental data independently"，但没有任何一致性指标（如组内相关系数）来支撑这一说法。规范的做法是逐图给出 n 的定义、中心值、离散度与精确 P 值，本文只做到了一部分。这种不一致会让读者在做荟萃分析或系统综述时无法统一提取效应量，只能放弃这批数据。这一条对二次研究的影响最大，也最容易被作者忽略，因为它在单篇阅读时不造成障碍。

### 人体血浆的方法节没有对应的结果

Methods 有一节 "Study approval / Human plasma sample"，写 "Fresh plasma was separated with centrifugation from peripheral blood obtained from healthy donors. The study protocol was approved by the local ethics committee."。全文的结果部分没有使用人血浆的数据，也没有说明供者人数、纳入标准与伦理批号；"the local ethics committee" 既无机构名称也无编号。一段没有对应结果的方法描述留在正文里，通常意味着相关数据被移入补充材料或删除，但两种情况都没有交代。按通行规范，人体样本即使只用于方法建立，也应给出例数、来源与伦理批号；此处三项皆缺，属于可以一次补全却未补全的信息。也可能这段方法是为后续研究预留的，但即便如此，也应注明"数据未在本研究中使用"。

### 蛋白组学与补充材料都没有随文本提供

Results 只写 "Using proteomic analysis, we discovered that lysosome function was significantly involved in this process (Fig. 4a and Supplementary Fig. 2A-D)"，KEGG 富集的具体条目、蛋白数、阈值全部指向补充图。所据文本中补充材料仅有指向期刊站点的一行说明，实体缺失；Fig. 4a 本身是一张通路条形图，没有标注显著性与蛋白计数。读者因此无法判断"溶酶体功能"是富集分析的首位条目还是从一长串条目中挑出来的一条，而这正是后续全部机制工作的起点。蛋白组学在 2018 年已有通行的报告要求（平台、搜库软件、FDR、数据存放），本文一条都没有落实，这在方法学上比结论本身的问题更基础。

### 示意图被放在结果序列里，语言层面的错漏同时存在

Fig. 7 的图注是 "Summary scheme outlines the proposed pathway"，四个子图（a–d）都是手绘通路而非实验数据，却与 Fig. 1–6 并列编号，读者容易在快速浏览时把它当作结果图。文本层还有明显问题：页首残留 "1234567890():,;" 这样的排版占位串，正文用 "These data indicate an increase in lysosomal pH" 这样的强判断来概括一张吖啶橙染色的颜色变化（该染料只能半定量反映 pH，且没有校准曲线）。此外还有若干非标准表达与拼写错误散见于结果段。这些细节单独看都不致命，但集中出现在同一篇论文里，会让人怀疑稿件在投稿前是否经过完整的语言与格式校对。

### 数据可得性完全缺失

全文没有 Data availability 一节，没有蛋白组学数据的存放编号，没有原始图像，也没有源数据表。对于一篇包含蛋白组学、双光子活体成像、电镜与免疫印迹四类数据的研究，缺这一节意味着四类数据都无法被第三方复核。该刊在 2018 年已要求作者声明数据可得性，本文的缺失属于体例层面的硬伤，而非可选项。实际影响是：读者既无法验证蛋白组学的富集结论，也无法复核双光子图像的定量，而这两项恰是全文最新颖的部分。补一份源数据表与一个组学存放编号，成本远低于重新做实验，收益却是让结论可被验证。

### 无法核实（需补充材料）

摘要中 claudin-5 的 p < 0.05 究竟对应体内还是体外；Fig. 3b 与 3g 各组的原始灰度；人体血浆样本的数量、用途与伦理批号；蛋白组学的完整方法与数据存放；补充图 S1–S3 的实际内容；吖啶橙实验的校准与定量；Fig. 7 各步骤是否有对应的实验支持——以上均无法从所据文本核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已通过同行评审"当作事实。所据文本为出版方 PDF 的文本抽取，页首含 "Zhan et al. Cell Death and Disease (2018)9:683" 与 DOI，文末有 "Received: 1 February 2018 Revised: 3 May 2018 Accepted: 8 May 2018"，首页标注 "Edited by A. Stephano."，说明经过了收稿、修回、接收流程并有一位处理编辑。文本内没有评审人姓名、评审报告或 peer review information 字样；该刊当时不公开评审报告，评审人数与深度无法确认。文章为开放获取，版权页写 "© The Author(s) 2018"，未提及预印本、勘误或更正；Supplementary Information 只有一行网址，实体未随文本提供。作者共十四人、分属九个单位，通讯作者为 Dehua Chui 与 Lemin Zheng。

DeepSeek
