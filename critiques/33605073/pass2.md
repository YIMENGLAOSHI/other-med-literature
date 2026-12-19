# m6A 结合蛋白 YTHDF1 抑制 EBV 复制并促进 EBV RNA 降解（*EMBO Reports*，2021）
证据基础：全文（*EMBO Reports*，2021；DOI: 10.15252/embr.202050128）

## 第二遍：证据强度、偏倚与结论边界

### 全部实验都是敲低，没有一次回补
从 Fig 3B 到 Fig 7I，支撑"YTHDF1 抑制 EBV"的证据全部是 siRNA 敲低；两条序列（siY1-1、siY1-2）并行使用在一定程度上降低了脱靶疑虑，但全文没有 siRNA 抗性 YTHDF1 的回补实验，也没有过表达 YTHDF1 观察病毒复制是否进一步下降。唯一涉及过表达的是 RIP 实验中的 myc-YTHDF1（Fig 5C、Fig 6B–D），其读出是结合而非功能。因此"敲低后病毒复制增强"仍与"敲低引起的细胞状态改变（包括干扰素通路）间接促进病毒"相容，这在 Appendix Fig S3 已显示大量宿主通路受影响的前提下不是可以忽略的替代解释。

### m6A 依赖的证据止于一段 262 nt 质粒，没有重组病毒
最关键的一步是"YTHDF1 识别的是 m6A 位点本身"：作者构建了 BZLF1 1–262 nt 的野生型与 A>T 突变质粒，在 CNE2EBV 中共转染后做 MeRIP-qPCR 与 Myc-RIP（Fig 2E、2F、5C），并用同一对质粒做了 ZAP、DDX17、DCP2 的 RIP（Fig EV5A–C）。这条设计是干净的，但它测的是游离质粒转录本在人为长度片段上的行为：既没有把 A47/58 的突变引入 EBV 基因组（同源重组或 BAC 系统），也没有在 4SU/PA-m6A-seq 层面确认这两个位点在选择实验中就是甲基化位点。此外，A>T 突变是否改变 Zta 的编码序列、野生型与突变质粒转录本丰度是否相当，正文均未说明。

### m6A 峰的检出依赖转录本丰度，跨感染阶段的比较未做归一
Results 把"不同感染阶段 m6A 水平不同"作为第一个结论，依据是 MeRIP-seq 的峰分布（Fig 1A、Fig EV1）与若干 MeRIP-qPCR（Fig 2B、2D）。但 MeRIP-seq 的峰强度同时取决于甲基化比例与转录本丰度，而 EBV 基因在潜伏与裂解期的表达量相差数个数量级：BZLF1 在裂解期本就大量转录，峰更高可能只反映 reads 更多。文中提到 "there were differences in the expression levels and m6A levels of EBV transcripts among B cells, NPC cells, and tissue samples (Fig EV1)"，但没有给出以输入 reads 归一后的甲基化比例，也没有对峰区做定量（如 m6A/input 的 log2 比值分布）。在 EBV 转录本丰度随裂解进程变化数个数量级的前提下，峰高与甲基化率之间的对应关系必须单独论证，否则"不同感染阶段修饰不同"可能只是"表达量不同"的另一种说法。

### 三个 reader 都抑制 EBV，YTHDF1 的不可替代性没有建立
Fig 3D 显示 "the knockdown of METTL3, METTL14, YTHDF1, YTHDF2, or YTHDF3 promoted the lytic replication of EBV"。若 YTHDF2 与 YTHDF3 同样抑制裂解复制，则"YTHDF1 是那个读者"这一命题需要额外证据。作者的应对是 Fig 5D（敲低 YTHDF2/3 不影响 YTHDF1 与 BZLF1/BRLF1 的结合）与 Fig 6F（敲低 YTHDF2/3 反而增强 YTHDF1 与 DDX17 的互作，推测"竞争结合 DDX17"）。这两个结果说明三者不完全冗余，但都没有排除一种更简单的解释：三条 reader 各自独立地促进降解，敲低任一条都足以让病毒复制上升。缺少三敲低与单回补的组合，reader 的特异性仍是推断。若三者确实各自独立地促进降解，领域对"reader 分工"的理解反而更需要三敲低加单回补这类组合实验来厘清。

### "招募 ZAP、DDX17、DCP2"是分别测到的结合，不是同一复合物
证据链是：Flag-YTHDF1 pull-down 质谱鉴定到 ZAP 与 DDX17（Fig 6A）；co-IP 在 293T 确认 YTHDF1 与 ZAP、DDX17、DCP2 互作（Fig 6B–D）；内源 IP 在 CNE2EBV 重复（Fig 6E）；免疫荧光显示共定位（Fig EV4F）；各自的 RIP 显示三者都能富集 BZLF1/BRLF1 mRNA（Fig 7G）。这些都是成对的二元互作，没有任何实验显示四者同时存在于同一转录本上（例如序列 IP 或交联免疫沉淀），也没有体外重构体系证明 YTHDF1 的存在使 DCP2 对这段 RNA 的脱帽速率上升。Fig 7D、7E 的脱帽读数（XRN1 处理后剩余比例）是间接指标，且缺少加帽 RNA 的阳性对照与消化不完全的对照。缺这两项时，"加帽比例升高"也可能只是 XRN1 消化效率在同一批 RNA 上波动。

### 结论边界
本文能支持的最小命题是：EBV 的多个转录本（含 BZLF1、BRLF1、EBNA1、BNLF2a）带有 m6A 修饰；在 NPC 与 B 细胞系中敲低 YTHDF1 会升高 BZLF1 与 BRLF1 的 mRNA 与蛋白、提高 EBV 拷贝数与上清病毒量；YTHDF1 可与 ZAP、DDX17、DCP2 结合并与 BZLF1/BRLF1 mRNA 结合，敲低 YTHDF1 后这两条转录本的半衰期延长、5′ 端加帽比例升高，且 YTHDF1 对 BZLF1/BRLF1 的抑制作用在 XRN1 敲低后消失。它不能支持的是："YTHDF1 招募三者形成降解复合物"这一四元模型（缺共结合与重构证据）、"m6A 位点是因果要素"（只有质粒突变，无重组病毒）、以及摘要末句"These findings contribute novel targets for the treatment of EBV-associated cancers"——全文没有任何体内实验、没有针对 YTHDF1 的干预在动物或类器官中的效果数据。

### 无法核实（需补充材料）

- siRNA 抗性 YTHDF1 的回补实验；
- 携带 A47/58 突变的 EBV 重组病毒；
- 野生型与突变质粒转录本的等量性验证；
- m6A/input 归一后的定量比较；
- YTHDF1、ZAP、DDX17、DCP2 与同一转录本共结合的证据；
- 体外脱帽重构实验与加帽 RNA 阳性对照；
- 三敲低（YTHDF1/2/3）与单回补组合；
- 动物或类器官中的 YTHDF1 干预实验；
- 各 siRNA 的脱靶评估（转录组层面）；
- 干扰素通路在敲低后的变化。

DeepSeek
