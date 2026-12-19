# 社论：复杂人类疾病的整合遗传学与多组学（*Frontiers in Genetics*，2025）
证据基础：全文（*Frontiers in Genetics*，2025；DOI: 10.3389/fgene.2025.1574431，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一段模板占位符被留在了正文里

最后一段写"its implementation into clinical settings remains challenging and requires standardized data generation and Research Topic, robust methods to process and analyze the data, comprehensive validation via functional and clinical studies, training for clinicians to interpret and utilize multi-omics data in the practice, and ethical (data privacy and safety) considerations, and regulatory review and approval processes"。句中的"standardized data generation and Research Topic"读不通：Research Topic 是 Frontiers 对专题合集的叫法，出现在这里显然是某次改写时把"报告标准"之类的词替换成了模板变量而没有替换回来。这句话是全篇唯一一段"展望"，也是社论作者表达判断的地方，占位符留在这里，说明定稿前没有人通读过。

### 并列结构的连接词断了，五个障碍变成一个长句

同一段的那句从"standardized data generation"一路数到"regulatory review and approval processes"，中间用了三次"and"：第一次在"generation and Research Topic"之后，第二次在"considerations"之前，第三次又接上"regulatory review"。按语法，这一串应当是五个并列项，实际读起来像六个。社论是最讲究句法清楚的文体，因为它的读者是快速浏览的同行；一句话里出现三个 and 而无分号或编号，读者必须回头重数。类似的松散在别处也有：引言写"including but not limited to transcriptomics, proteomics, metabolomics, and microbiomics"，这个短语在同类社论里出现频率极高，用在这里等于没有限定范围。

### 作者贡献列了五个缩写，正文却没有一处署名

`Author contributions` 写"HG: Writing–original draft, Writing–review and editing. CL: Writing–original draft, Writing–review and editing. JL: Writing–original draft, Writing–review and editing. ML: Writing–original draft, Writing–review and editing. IA: Writing–original draft, Writing–review and editing."，五个人，五个缩写，五个人的贡献描述完全相同。这段文字不提供任何信息：读者无法知道谁构思了专题、谁写了哪一段、谁负责与五篇论文的作者沟通。五个人的贡献一模一样，在编辑类文章里几乎不可能，更像是模板默认值。文首的作者署名（本文所属单位标注为医学信息学教研室，署名者为李淼新）与这里的缩写之间也没有对应关系可查，读者要确认通信作者得去出版方页面。

### 五篇被讨论的论文没有一条完整题录

`## References` 只有一条："miRcorrNet: machine learning-based integration of miRNA and mRNA expression profiles, combined with feature grouping and ranking"。正文里被讨论了五次的 He et al.、Deng et al.、Wang et al.、Zou et al.、Unlu Yazici et al.，一篇都没有进入参考文献表，也没有给出各自的 DOI 或文章编号。这在 Frontiers 的专题社论里通常是靠超链接解决的（每处 et al. 指向该文），但纯文本版本里链接不可见，于是读者拿到的是一份"只提名不指路"的介绍。社论的核心功能之一就是把专题内的文章串起来供人引用，这一条缺失直接削弱了它的实用价值。

### 单条参考文献撑不起"过去二十年"的判断

引言那句"Over the past two decades, genome-wide association studies (GWASs) have reported numerous susceptibility loci that provide useful insights into the molecular etiology of complex human disorders"是一个关于整个领域的历史判断，按学术写作的常规应当指向 GWAS Catalog 的统计或一篇标志性综述。全文唯一的参考文献是 miRcorrNet，与这句判断毫无关系。也就是说，这篇社论在陈述领域现状时是零引用的，在介绍具体研究时也是零引用的（只有 et al. 的姓氏）。对一篇旨在"提供 cutting-edge research"概述的文字，这个引用密度低到无法核查任何一句话的出处。

### 没有任何资助声明与数据可得性说明

正文的结构是：引言 → 五段介绍 → 展望 → `Author contributions` → `Conflict of interest` → `Generative AI statement` → `Publisher's note` → `## References`。没有 Funding 段落。Frontiers 的编辑类文章通常也需要声明资助（若专题由基金支持）或明确写"无资助"。本文既没有写有，也没有写无，读者无法判断这个专题是否有资助方参与选题。数据可得性一段的缺失在此类文章中属正常（无原始数据），但正文也没有说明五篇论文的数据是否公开、GEO 编号是否可核（只在转述中提到了 GSE21321、GSE15932、GSE13355、GSE14905、GSE30999、GSE34248、GSE41662、GSE53552、GSE150672 九个编号，没有一个是本文自己核验过的）。

### 利益冲突段落自认编委，却仍声称不影响评审

`Conflict of interest` 写"The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest."，紧接着写"The author(s) declared that they were an editorial board member of Frontiers, at the time of submission. This had no impact on the peer review process and the final decision."。第二句是必要的披露，值得肯定；但"had no impact"是一个结论，而不是一个可以被读者验证的事实。对一篇由编委撰写、评价本刊专题内文章的社论，读者会想知道这五篇是否经过独立审稿人、社论本身是否经过外部评审。文中没有这些信息，只有一句自我声明。

### 生成式人工智能声明与文本状态

`Generative AI statement` 写"The author(s) declare that no Generative AI was used in the creation of this manuscript."。这条声明本身是规范的一部分，应当肯定。但它与正文里那处"standardized data generation and Research Topic"的占位符形成了一点张力：如果文本经过人工逐句校对，这类模板残留通常会被发现。这不是在质疑声明的真实性，而是在说明这份文本的校对程度——一份两千词的社论出现一处读不通的占位符、一处三重 and 的长句、五个完全相同的作者贡献描述，说明它离"可以代表编者判断"还差一轮编辑。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，也没有出版方的分栏信息，因此无法从版式判断这是出版方定稿还是接收稿。正文没有 `Peer review` 小节，末尾只有 `Author contributions`、`Conflict of interest`、`Generative AI statement`、`Publisher's note` 与 `## References`；社论本身是否经过外部同行评审，文本中只有"had no impact on the peer review process and the final decision"这一句间接表述，评审类型（开放评审、单盲或双盲）没有任何交代。正文未见预印本、勘误、更正或版本更新声明。元数据没有 peer_reviewed 记录，也没有随文附出的评审报告，故这篇社论自身的评审过程、以及被讨论的五篇论文的评审细节，均无法核实。

DeepSeek
