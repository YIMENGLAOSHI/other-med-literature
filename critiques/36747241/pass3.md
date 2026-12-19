# CEBPα/miR-101b-3p 通过促进小胶质细胞焦亡加重广州管圆线虫感染所致脑膜脑炎（*Cell Communication and Signaling*，2023）
证据基础：全文（*Cell Communication and Signaling*，2023；DOI: 10.1186/s12964-023-01038-y，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 伦理声明与本文实际做的动物实验直接冲突

`## Ethics approval and consent to participate` 一节只有三个字"Not applicable."。但正文中（未标小节名）的"Animals and ethics"写"All animal experiments were approved by the Sun Yat-sen University Committee for Animal Research"，并且全文使用了 BALB/c 小鼠、大鼠、感染过的光滑双脐螺与 1.5 × 1011 v.g./mouse 的 AAV 注射。一份声明"不适用"的伦理条目与一段自陈已获动物伦理批准的方法，二者不能同时为真。动物伦理批准号、批准日期与许可证编号在全文均未出现。对一项涉及活体感染与病毒载体递送的研究，这不是排版瑕疵，而是可审查性的缺口：读者无法确认批准范围是否覆盖了 AAV 递送与颅内取材。

### "所有数据都在本文中"与一篇用了 RNA-seq 的论文不相容

`## Availability of data and materials` 全文只有一句"All data generated or analysed during this study are included in this published article."。而正文至少三处依赖高通量数据：转录因子筛选用到"RNA-seq data"并据以得到 49 个上调 TF，Fig. 3E 用"Transcriptome data"区分凋亡与焦亡相关基因，Fig. 4D 的韦恩图直接由三套来源求交。这些数据的平台、比对、定量、差异阈值与登录号一概没有，全文检索不到任何 SRA 或 GEO 编号。对一篇结论依赖转录组筛选的文章，"数据已包含在本文中"这句声明不能成立，也使得第一遍提到的 TF 筛选链条无法被任何人重跑。

### 讨论里出现了本文从未做过的实验对象

讨论中写"Here, we found that miR-101b-3p was a pro-inflammatory factor in EOMA"。EOMA 是小鼠血管内皮瘤细胞系，在方法、结果与图注中均未出现，本文唯一使用的细胞是 BV2。这一句要么残留自另一份稿件，要么细胞系名称写错；无论哪一种，都说明该段文字没有与实验记录逐句对照。同一段还有"we testified that miR-101b-3p blocking received alleviation"这样的表达，"testified"与"received"都不是实验报告用词，读者会怀疑整段是套用模板改写而成。

### 图号与面板号错位，按图核对会落空

`CEBPΑ directly activates pre–miR-101b transcription` 一节的图注把双荧光素酶放在 H 面板，正文却写"CEBPα had high transcriptional activity on vector 2 (Fig. 5H)"，而该节其余引用全部是 Fig. 4A–4G，唯独这一处跳到 Fig. 5。讨论末段又写"by activating miR-101b-3p expression (Fig. 6)"，正文可检索到的编号只到 Fig. 5，Fig. 6 是否就是那张机制示意图、其图注写了什么，无法核实。图注本身也不是自明性写法：整段图注被写成叙述句，例如"F Cuticle damage of stage IV larvae in mouse brains was alleviated after miR-101b-3p inhibition; rats (permissive hosts) were used as controls in E, F"，把结果结论塞进图注，却不给 n、误差棒定义与检验方法。

### 命名、单位与拼写：一批需要逐条更正的小错

同一蛋白以 CEBPα、CEBPΑ（希腊字母大写 Alpha）与 C/EBPɑ 三种写法出现；小鼠 miRNA 写作 mmu-miR-101b-3p，也写作 Mmu-miR-101b-3p；"A.cantonensis"缺空格；"Brian tissues were fixed in 4% paraformaldehyde"应为 Brain；"microglia pyroptopsis"缺字母；背景段末句把 miR-101b-3p 误写成 miR-10b-3p。细胞培养一节写"100 U/mL of penicillin and 100 mg/mL of streptomycin"，链霉素 100 mg/mL 比常用工作浓度高三个数量级，疑为 μg/mL 之误，而这类单位错误会直接影响他人重复实验。`## Abbreviations` 只列了 6 条，正文高频使用的 AAV、NLRP3、GSDMD、ASC、TUNEL、IL-1β 等均未收入，缩写表与正文不匹配。单条都不致命，但集中在同一篇里，说明校样阶段没有做过一次通读。

### 摘要表头重复正文，Table 1 的两行被挤成一格

文首的"Background / Results / Conclusions"三段式之后，正文又从"Background"重新开始，同一段背景在结构摘要与正文中各写一遍，措辞几乎一致（"Angiostrongylus cantonensis, first found in 1933 by Chen Xintao in Guangzhou"只出现在正文，而"A. cantonensis infection can induce acute inflammation"在摘要与正文各出现一次）。更实际的缺陷在 Table 1：抽出的表格文本是"Target name Forward primer Reverse primer Mmu-miR-101b-3pRno-miR-101–2-3p GGGCTACTGTGATAGCTAAAAGGGCTACTGTGATAGCTAAAA mRQ 3′Primer in Takara kit"。小鼠的 mmu-miR-101b-3p 与大鼠的 rno-miR-101-2-3p 被并进同一个单元格、共用同一对引物，而正文又声称比较了小鼠与大鼠两个物种的 miR-101b-3p 表达水平（Fig. 1B）。若两者真的共用一条正向引物，跨物种比较的特异性就无法成立；若是排版把两行压成一行，则表格失去了自明性。无论哪种情况，这张表都需要重排，并标明每对引物的退火温度与产物长度。

### 没有报告规范声明，补充材料只有编号没有清单

全文没有出现 ARRIVE、STROBE 或任何动物实验报告规范的声明，也没有按 ARRIVE 的关键条目组织方法（样本量、随机化、盲法、排除标准、伦理批号均缺）。补充材料以"Additional file 1: Fig. S1a"至"S1e"的方式被引用五次（TF 预测、韦恩图、报告基因质粒示意），但正文没有一句说明补充文件里还有什么；"Supplemental Video S1"被用来支持"walking abilities were improved"，而视频的拍摄条件、评分者与评分方法都没有交代。摘要结构里还嵌入了"Video Abstract"与"Supplementary Information"两行，其下只有一句"The online version contains supplementary material available at 10.1186/s12964-023-01038-y"，这属于出版方模板文字，不构成对补充材料的实质说明。对一篇无法给出 n 的动物实验，若连补充材料清单都不存在，外部读者没有任何途径去核对本文的分母。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：`## Funding` 列出国家自然科学基金 81871682、81902081 及广东省、广州市项目共六项，`## Competing interests` 声明无利益冲突，`## Author contributions` 按贡献分工列出七位作者。

DeepSeek
