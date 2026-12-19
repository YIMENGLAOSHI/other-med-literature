# 细胞自主的 GABA_A 受体对 NMDAR 介导的突触传递、LTP 与空间记忆不可或缺（*EMBO Reports*，2025）
证据基础：全文（*EMBO Reports*，2025；DOI: 10.1038/s44319-025-00538-x，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### Synopsis 块里同一句结论出现了两次

摘要末句是 "This study establishes a link between GABAAR function and NMDAR signaling in CA1 pyramidal neurons, uncovering a potential new mechanism for maintaining excitation–inhibition balance in the brain."，而 Synopsis 的第二条要点紧接着又原样重复了这一句，中间只隔一条关于β亚型的要点。这是终稿编辑层面的疏漏：读者会以为自己看错了，或以为两个小节各有独立的判断。EMBO Press 的 Synopsis 设计本意是给出三条"要点"，重复摘要句使这一块失去信息增量。

### 图注里有三处 "AVOVA"，还有一处小鼠品系写错

Figure 6A、Figure 6C 与 Figure EV3 的图注都把单因素方差分析写成 "one-way AVOVA with Bonferroni's test"；同一个缩写错误重复三次，说明这些图注是复制粘贴后未校。试剂表里野生型小鼠写作 "Mouse: wild-type C57L/6J mice"，标准品系名是 C57BL/6J，多了一个 L、少了一个 B。这类错误不改变结果，但在一篇需要读者按品系回溯遗传背景的论文里，品系名写错会直接影响复现时的选鼠。

### 命名体系两套并行，读者需要自己做映射

正文与图注交替使用 "β123-CRISPR"（指病毒与小鼠）与 "β1–3 gRNA"（指构建体与转染组），两者在 rescue 实验里指同一套 gRNA 但宿主不同（体内病毒 vs 体外转染）。Figure 3C 的分组标签是 "β1–3 gRNA""β1* + β1–3 gRNA" 等，Figure 1E 的分组标签是 "β123-CRISPR"，读图时需要自行判断哪一套。图注中 "β3*302C" 与正文 "β3*Y302C" 也是两种写法。对一篇分组多达六组、跨体内外两套体系的论文，命名不统一会显著增加复现时的对号成本。

### 图注质量在同类文献中偏上，但关键比较矩阵仍缺

多数图注都给出了 n、N、误差定义与检验名称，甚至标出了具体 P 值（如 Figure 2A 的 **P = 0.0013、***P = 0.0001），这在电生理论文里并不常见。不足集中在两处：Figure 6A 给出一串 P 值（Control vs β123-CRISPR *P = 0.0117；Control vs β123 + DCS P > 0.99；β123 vs β123 + DCS **P = 0.0083）却未说明三组之间是否还有其他比较、Bonferroni 校正了几个比较；Figure 5C 只给 Day 4 与 Day 5 的 P 值，未说明整体时间×组别检验的结果。Figure 1E 的 "n = 8, 13 from 3 or 4 mice, respectively" 中 "3 or 4" 没有指明哪一组对应 3 只、哪一组对应 4 只。

### 时间窗口在正文、方法与图注三处写法不一

Figure 1B、1C 的实验流程写病毒注射在 "P28-P35"，"Animals" 一节写购入的是 "P28-30" 的小鼠，"Stereotactic injection of AAV" 一节只写 "returned to its home cage for 4-week recovery"，没有给出实际注射日龄；电生理的时间点写作 "Around 4 weeks after injection"。行为学部分更含糊："adult male Cas9 mice expressing β123-CRISPR or control vector" 没有给出测试时的周龄与体重范围，而水迷宫成绩对月龄敏感，4 周病毒表达期加训练期意味着测试时已是 2–3 月龄，文中没有任何一处把这个数写出来。同样，PTZ 实验写 "infected 5 weeks later"，与其余实验的 4 周不一致，未说明为何不同。

### 报告规范：ARRIVE 未声明，动物伦理只有机构名

"Animals" 一节写 "All animal experimental procedures were approved by the Animal Care and Use Committees of Sun Yat-sen University"，没有批号、没有批准日期。全文没有声明遵循 ARRIVE，没有动物纳入排除标准，没有人道终点描述（PTZ 诱发癫痫的实验尤其需要，因为评分表里第 5 档就是死亡）。行为学部分没有交代实验者是否盲法、动物如何分配到各组、笼位是否随机化——这些正是 ARRIVE 2.0 的核心条目。

### 资助与致谢整体缺席

`## Author contributions` 里 Jing-jing Duan 与 Yuan Lin 的角色都含 "Funding acquisition"，但全文没有 Funding 小节，也没有 Acknowledgements。这意味着读者无法知道哪些基金支持了这项工作、资助方是否参与了设计、分析与投稿决定。对一篇涉及病毒制备、多个基因编辑构建体、两套行为学与大量电生理的作品，资助信息的缺失是报告完整性的实质缺口，而不是格式瑕疵。

### 可复现性：材料与溶液配方给得极细，原始数据只到"源数据记录"

加分项很实在：试剂表逐条给了 RRID 与货号（GluN1 SYSY 114003、β1 SYSY 224703、β2 Sigma AB5561、β3 Sigma SAB2100880），三条 sgRNA 序列（GABRB1 GCCGCGAGGGCTTCGGGCGT 等）与基因分型引物全部列出，质粒来源标注到 Addgene 编号（pSpCas9(BB)-2A-GFP #48138、pCAG-Kir2.1-T2A-tdTomato #60598、Kir2.1Mut #60644），立体定位坐标（AP −1.7、ML ±1.5、DV −1.5 mm）与注射速度（100 nl/min）齐全，电生理内外液逐成分列出浓度与渗透压，统计软件写明 GraphPad Prism 7.0、Igor Pro、ImageJ 与 TopScan 3.0。缺口在数据一端：`## Data availability` 写 "This study includes no data deposited in external repositories"，只把图表面板的源数据指向 biostudies:S-SCDT-10_1038-S44319-025-00538-x；逐细胞原始波形、Mini Analysis 的检出参数与每组细胞清单都没有公开，第三方无法复算任何一个 n 或 P 值。

## 版本与同行评审状态

本文元数据没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML，无页码与期刊页眉页脚，无法据版式判断所见为出版方定稿还是接收稿。EMBO Press 系列期刊通常在文末附 "Peer Review" 段落说明评审过程，本文的 HTML 全文只有 `## Author contributions`、`## Data availability`、`## Disclosure and competing interests statement` 与 `## References`，没有评审历史，期刊的评审类型（开放评审、单盲或未声明）在正文中无法核实。全文未提及预印本、勘误、更正或版本更新；`## Disclosure and competing interests statement` 仅一句 "The authors declare no competing interests"，不涉及评审透明度。资助信息的缺失使版本回溯也少了一条线索。

DeepSeek
