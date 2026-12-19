# m6A 结合蛋白 YTHDF1 抑制 EBV 复制并促进 EBV RNA 降解（*EMBO Reports*，2021）
证据基础：全文（*EMBO Reports*，2021；DOI: 10.15252/embr.202050128）

## 第三遍：写作、报告规范与可复现性

### 试剂与方法记录的水平高于同类论文，但仍有两处空白
抗体全部给到货号且区分了用途：anti-YTHDF1（WB，ab99080）、（RIP，17479-1-AP）、（IF，66745-1-Ig），DCP2 A302-597A、DDX17 ab180190、ZAP PA5-31650、BZLF1 sc53904、ACTB 66009-1-Ig，BZLF1 片段序列、SELECT 的引物与反应条件（40 nM 上/下游引物、5 µM dTTP、0.01 U Bst 2.0、0.5 U SplintR）都写得可照做。两处空白是：细胞系只写 "All cells were tested to ensure that they are free from Mycoplasma infection"，没有 STR 鉴定，而 CNE2 与 HK1 均为鼻咽癌细胞系、C666 为 EBV 阳性淋巴母细胞样细胞，身份可追溯性对结论有实质影响；瞬时转染的质粒用量、细胞密度与 DNA 比例也未给。缺少这些，Fig 6B–D 的 co-IP 与 Fig EV5 的 RIP 在他人实验室难以一次复现，而这两组图恰好是"复合物"论证的骨架。若补上转染试剂的批号与 DNA 总量，Fig 6 与 Fig EV5 的可重复性会明显改善。

### 一篇已经发布过更正的文章
文章首页脚注写 "Correction added on 7 April 2021, after first online publication: The affiliation footnotes of ... were corrected from 3,8 to 4,8"（涉及其中一位作者的署名单位脚注）。这是一处署名单位层面的更正，与数据无关，但它说明所据文本是 2021 年 4 月 7 日之后的版本；读者若引用了 2 月 19 日的初版，单位信息会有出入。全文没有其他勘误、没有撤稿或关注声明。对读者而言，实际影响是：引用该文时应确认所引版本为 2021 年 4 月 7 日之后，否则署名单位与本文的院系归属都会出现偏差。对本批判而言，这条更正还提示：院系归属应以更正后的版本为准。

### 统计一句话覆盖了所有设计
"Statistical analyses" 段落只说明用双尾非配对 t 检验、n ≥ 3、P < 0.05。这一句话要同时覆盖：两组比较（绝大多数面板）、时间序列（ActD 的 0/0.5/1/2 h）、剂量/条件梯度（无）、以及相关性（无）。时间序列用逐点 t 检验会忽略整体趋势与重复测量结构；而 Fig 5G、5H 的图注干脆没有任何检验与 P 值。相对地，图注在 n 与重复方式上写得相当规范（"n = 3 biological replicates"、"n = 4 biological replicates"、"means SD"），这一点优于许多同类文献。缺的是对重复测量与多面板比较的处理说明：Fig 5G、5H 的时间序列与 Fig 3、Fig 4 的十余组并列比较，都需要比"非配对 t 检验"更具体的描述。

### 同一细胞系在正文与图注里有两个名字
Results 写 "The examined samples included NPEC1-Bmi1 cells and HK1 cells with acute EBV infection"，而 Fig 4E、4F 的图注写 "EBV-infected HK1 or NPEC2-Bmi1 cells at 24 hpi"。Methods 同时列出 NPEC1-Bmi1 与 NPEC2-Bmi1 两株永生化原代鼻咽上皮细胞。究竟是两株都做了、还是图注笔误，正文没有交代，读者无法判断 Fig 4E、4F 的 YTHDF1 表达数据来自哪一株。同类问题还有 Fig 3 的一段文字："knockdown of METTL3, METTL14, or YTHDF1 significantly increased the ratio of GFP-positive HK1 cells (Fig 3B), while the ALKBH5 knockdown could reverse this phenotype"，"reverse this phenotype"指的是把升高逆转回下降，还是逆转回对照水平，语义不清，而这一步恰是"m6A 抑制感染"论证的支点。原文这句 "while the ALKBH5 knockdown could reverse this phenotype" 可以有两种读法：把 GFP 阳性率的升高拉回对照水平，或把结论方向逆转；两种读法对"m6A 抑制感染"的支持强度并不相同。

### 数据可得性的完成度较高，但"key raw data"指向不明
Data availability 给出两条：原始数据上传至 Research Data Deposit（RDD 编号 RDDB2021001069），测序数据存入 BIG Data Center 的 GSA（PRJCA004279，链接指向 gsa-human）。测序数据有明确 accession，这在 2021 年的病毒学论文中属于较好实践。含糊之处是 "The key raw data" 这一措辞——哪些算 key、未上传的部分是什么（免疫印迹原图、流式原始文件、ActD 时间序列的 Ct 值）没有说明；gsa-human 属受控访问，第三方需申请，复现门槛因此高于 GSA 公开库。补充材料以 Appendix Figure、Dataset EV1–EV5 形式给出，峰位、引物与质粒序列都可查，这是加分项。若要进一步达标，应把 MeRIP-seq 与 PA-m6A-seq 的原始 fastq 一并存入公开库，并在文中列出每个样品的测序深度，使峰图可以被重新画出。

### 摘要与讨论的落点超出数据
摘要末句 "These findings contribute novel targets for the treatment of EBV-associated cancers"，讨论末段写 "with the hope of uncovering novel therapeutic targets"。全文没有任何化合物、抗体、基因编辑或动物实验去检验"靶点"这一说法；连 YTHDF1 过表达的剂量效应都没有。引言中"EBV 与 10% 的胃癌相关"等背景数字引自二手综述而无具体统计口径，属于可接受的背景写法，但当它与"治疗靶点"的结论并列时，读者容易高估转化程度。更准确的写法是把落点限定在"YTHDF1 是 EBV 裂解期转录本的负调控因子，可作为进一步验证的候选节点"，而不使用靶点一词。

## 版本与同行评审状态

所据文本为 EMBO Press 出版版 PDF，标注 2020 年 1 月 31 日收稿、2021 年 1 月 10 日修回、1 月 15 日接受、2 月 19 日在线发表，卷 22 文章号 e50128，并有 2021 年 4 月 7 日的单位脚注更正，可确认是更正后的正式版而非接收稿。版式内没有同行评审类型说明，也没有随文公开的审稿报告或预印本记录。因此本批判对写作与报告层面的判断只能按"已发表版本"对待，无法核对修回过程中哪些结论被削弱或加强。

DeepSeek
