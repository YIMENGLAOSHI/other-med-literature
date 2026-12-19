# 人类植入前上胚层干细胞与 8 细胞期类胚胎细胞的诱导方案（*STAR protocols*，2024）
证据基础：全文（*STAR protocols*，2024；DOI: 10.1016/j.xpro.2024.103446，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一份照着做的文档，步骤交叉引用全线失效

本文多处以前向引用的方式串联操作："Disperse the colonies and collect cells as described in steps 16–17"、"See detailed protocol in Step 12"、"Refer to step 24 for treatment of cells for sorting"、"Resuspend the ci8CLCs from STEP 34 with blastoid medium"、连接反应表里写 "linearized pT2-CAG-GFP (step 14.g)"。这些编号在 STAR Protocols 的排版里由客户端自动生成，而在本文所据的 PMC 正文里全部消失：正文只有 "Preparation I" 到 "Preparation V" 与不间断的段落，没有可对号的 1、12、14.g、16、17、24、34。同样的问题出现在向前引用上："Preparation IV" 里写 "see preparation 1"，大小写与编号体例都不统一。对一篇综述，交叉引用失效只影响阅读体验；对一份 protocol，它意味着操作链断裂——读者读到"把细胞按第 34 步重悬"时，无法知道第 34 步是哪一段。这不是作者的实验错误，却是这一版文本的可执行性缺陷，而可执行性是本刊唯一的产品。

### 准备了却从未使用的试剂：LIF

"Materials and equipment" 的 "Preparation of Cytokines" 段落明确写 "Reconstitute with appropriate solvent according to the manual to make stock solutions... The stock solutions used in this protocol was made as following: BMP4 (100 μg/mL Stock), IL6 (200 μg/mL Stock), sIL-6R (200 μg/mL Stock), human LIF (100 μg/mL Stock)." KRT 里也列了 "Human LIF PeproTech Cat#300-05"。但翻遍四张培养基表——prEpiSC induction medium、GIX medium、ci8CLC medium、blastoid medium——没有任何一处出现 LIF。这不是无害的多余：人类 naïve 多能性维持的经典逻辑是 LIF/STAT3 通路，读者看到 LIF 被列进关键试剂却不在任何配方里，第一反应是"配方表漏了关键一味"，而漏掉的恰恰可能是维持 naïve 态的那一味。若 LIF 确实不用，正文应当删掉；若用而未列，四张表的浓度就都不完整。两种情况都指向同一件事：试剂清单与配方表没有做过一次对账。

### 表格的校对密度暴露出流程性疏忽

"Key resources table" 可逐条指出的排版错误有："B27 0supplement"（多一个 0）；"RRID: RRID:AB_355060"（前缀重复）；L-glutamine 的 "Cat#250300810"（Thermo 该系列常规为 25030081，多一位）；"Penicillin-streptomycin solution Thermo Fisher Scientific Cat# 15140122"（井号后多一空格）；"A83-01 Selleck Cat# S7692"（井号后多一空格）；"Ant-mpp"（应为 anti-mpp）。这些单看都是小数点级别的问题，但同一张表里同时缺了 anti-LEUTX 一抗——那已经不是排版问题，而是资源表与正文实验不匹配。两类错误出现在同一处，说明这张表没有被逐行核对过；读者据此判断"其余条目是否可靠"，答案只能是否定的。

### 参考文献只剩标题，唯一的溯源指引因此落空

摘要写 "For complete details on the use and execution of this protocol, please refer to Yu et al."，这是全文给出的唯一"上游论文"指引。但 `## References` 一节的条目全部只有题目，没有作者、没有期刊、没有年份、没有卷页与 DOI：例如 "Rolling back human pluripotent stem cells to an eight-cell embryo-like stage"、"8C-like cells capture the human zygotic genome activation program in vitro" 之类。读者无法据此判断哪一条是 Yu et al.，也无法判断本文与上游论文的边界在哪里——哪些图是新做的，哪些是重排的，哪些结论是从上游论文继承的。对 protocol 类文章，"与上游研究的关系"是学术诚信的核心信息，而这一版文本把它完全抹平了。附带一提，正文还有一处把 ZGA 写成 "zygote genome activation"，而该领域通行写法是 zygotic genome activation，同一概念在文内两种写法并存。

### 资助与数据可得性都停在"应要求提供"

Acknowledgments 一段写 "This study was supported by grants from the ( to J.W.), the ( to J.W.), the ( to J.W.), the ( to X.Y. and to M.Y.), and the ( to X.Y. and to M.Y.)"——五个括号全部为空，资助机构与项目编号一个都没有。Declaration of interests 只有 "The authors declare no competing interests."。"Data and code availability" 写 "This study did not generate new code. Any additional information required to reanalyze the data reported in this paper is available from the lead contact upon request."。"应要求提供"不是可得性承诺，它把能否复核的决定权交给作者。而对本文而言，最该无条件公开的恰恰是两样东西：Table S1 里的 LEUTX-tss 引物序列，以及 "See supplement file for the sequence of TSS region of LEUTX" 所指的那段 2231 bp 序列。没有这两样，任何人都无法重建这个报告基因，而重建报告基因是复用这套方案的第一步。补充材料不在本文本内，其是否存在、是否包含上述序列，无法核实。

### "化学限定"与"批次差异"两句话互相抵消

ci8CLC 培养基被描述为优化后的 "chemical-defined condition"，图形摘要亦写 "Prolonged ci8CLC cultivation with optimized chemical-defined condition"。但同一份文档反复强调批次与代次差异："The solubility and solvent of the chemicals and cytokines may vary from different lots"；"Depending on the starting primed human pluripotent cells used, the final concentration of A419259 can varied from 0.05–0.2 μM, Go6983 0.5–1 μM, GSK1120212 0.05-0.1 μM"；"Alternatively, A419259 can be replaced by CGP77675 (0.5-1 μM) in some PSCs lines"。一个组分的浓度可以在四倍范围内浮动、还可以整体换成另一种抑制剂，这已经不是"限定"配方，而是"按细胞系调参"的经验配方。把调参空间写清楚本身是诚实的，但标题与摘要里的 "chemical-defined" 会让读者以为是固定配方。两者并存时，读者应当相信后者。

### 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，故无页码、无期刊页眉页脚，无法从版式判断所读是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，不能据此确认评审状态。正文没有任何关于审稿流程、审稿人或编辑决定的说明，期刊采用何种评审类型（开放评审、单盲或未声明）在本篇文本中无从判断。全文未提及预印本、勘误、更正或版本更新；可确认的只有 DOI 10.1016/j.xpro.2024.103446 与 2024 年的出版信息。另需说明，本文出现的步骤编号缺失、参考文献只剩标题、资助信息为空三项，都可能来自 PMC 抓取时的结构化字段丢失，而非作者原稿如此；但在无法取得出版方排版版的前提下，这一版文本的实际可执行性只能按现状评价，是否存在后续更正亦无法核实。

DeepSeek
