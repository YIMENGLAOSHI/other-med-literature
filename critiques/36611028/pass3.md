# Omicron BA.2 感染后的抗体应答与交叉中和（*Signal Transduction and Targeted Therapy*，2023）
证据基础：全文（*Signal Transduction and Targeted Therapy*，2023；DOI: 10.1038/s41392-022-01305-3，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 作为研究快报，它没有方法节，也没有局限段

全文以「Dear Editor,」开头，正文六段，其后直接是作者贡献、数据可得性、竞争利益与伦理声明。没有 Materials and Methods 一节，所有实验细节压缩在 Figure 1 图注的一句「Neutralizing abilities were detected by incubating serially diluted serum samples with pseudotyped SARS-CoV-2 variants … and the NT50 was calculated by measuring the luciferase activity of infected hACE2-293T cells」里。研究快报的体裁允许压缩，但通常要求方法以补充材料形式随文提供；本文提到「supplementary Fig. S1」与「Supplementary information」，却没有说明补充材料中是否包含方法。同样缺失的是局限段：全文没有一句讨论样本量、采血时点、假病毒与活病毒的差异、未接种组只有 4 人这些限制，而是以「The continuous evolution of Omicron poses a great challenge to ancestral SARS-CoV-2 vaccine-induced or BA.1/BA.2 infection-induced herd immunity」收尾。对一篇将进入政策讨论的免疫学快报，缺少局限段不是体例问题，而是把判断的责任全部推给读者。

### 同一个对照株在两个地方写成两个名字

Figure 1a 的图注写「Specificity to spike variants (BA.2, D614, and Delta)」，正文开头即写「had high affinity for the D614G and Delta spike proteins」，Figure 1f–h 的图注又回到「SARS-CoV-2 D614」。D614 与 D614G 是两个不同的概念：前者是早期 Wuhan 参考株在此位点的基因型，后者是 2020 年成为全球主导的突变株。若实验用的是 D614G 刺突，全文应统一写作 D614G；若用的是 D614，则不应在正文里称 D614G。这一处混用影响的不只是一个名字：本文的核心叙事是"疫苗诱导的抗体偏向祖先株"，而"祖先株"到底是 D614 还是 D614G，直接决定了"偏向"的基线。

### 倍数的参照组表述允许两种读法

正文写：「the lowest activity was against BA.4/5, followed by higher activity against BA.2.12.1, which were decreased by 2.9-fold and 2.6-fold, respectively, relative to that found in the BA.2-breakthrough cohort with two vaccine doses (Fig. 1g)」。这句里的「relative to that found in the BA.2-breakthrough cohort with two vaccine doses」可以读成两种意思：一是"相对于同一组（两剂 + BA.2 突破感染）血清对 BA.2 的滴度"——即组内跨变异株比较；二是"相对于两剂组这一队列整体的滴度水平"——即组间比较。两种读法给出的科学含义完全不同，而全文有十余处类似的"某倍"表述，读者需要在每一处自行判断参照系。倍数在免疫学报告里是最容易被误读的量，参照组必须写成"相对于同一批血清对 X 株的几何平均滴度"这样的完整句式。

### 伦理与知情同意的表述重复且语法不成立

「Ethics」一节写：「The Ethics Review Boards of Sun Yat-sen University and the Centers for Disease Control of Shenzhen, approved this study. Written informed consent with approval of the Ethics Committees were obtained before the study. All participants provided written informed consent with the approval of the Ethics Committees.」三句话里，第二句的主语是 consent（不可数名词），谓语却用了 were；第二句与第三句表达的是同一件事，只是措辞不同；三句都没有给出伦理批准编号。对一项涉及 74 人次感染者采血、且采样由疾控中心协助完成的研究，批准编号与批件范围（是否包含 Delta 康复者的回溯性样本）是读者判断合规性的唯一依据。声明写三遍而不写编号，形式上满足栏目要求，实质上没有提供任何可核查的信息。

### 声明板块的结构有重复，资助声明缺失

「Supplementary information」这一标题在正文中出现两次，两次之间夹着一行「These authors contributed equally: Yiwen Zhang, Rong Li, Yuzhuang Li」，第二次标题下只有一句「The online version contains supplementary material available at 10.1038/s41392-022-01305-3」。这明显是排版拼接造成的重复。作者贡献写得具体（谁做实验、谁招募受试者、谁提供方向），竞争利益声明明确，数据可得性为「available from the corresponding author upon reasonable request」——对一组中和滴度数据，这条声明使第三方无法复算任何一个倍数。全文没有资助声明：一项涉及两个单位、四个队列、十余株假病毒中和实验的研究不可能没有经费来源，而 Nature 系列期刊要求披露资助方及其角色。参考文献只有五条，且只有标题、没有编号，正文也没有任何引文标注，读者无法判断哪些陈述有文献依据、哪些是本文的推断。

### 图中有一块数据没有交代来源与时间窗

Figure 1c 是「Frequencies of BA.1, BA.2, BA.2.12.1, BA.4, and BA.5 deposited in GISAID」，正文据此写「BA.4 and BA.5 variants were primarily reported in South Africa in January, and related cases rapidly increased, with a combined frequency of greater than 30% for all new Omicron infections globally」。这里没有给出频率统计的起止日期、纳入的国家或地区、最小样本量阈值，也没有给出来源数据的下载日期。GISAID 的频率曲线随时间快速变化，"大于 30%"在一个未标明时间窗的图上是无法核对的表述。这一段的功能是为后文的变异株选择提供流行病学理由，理由的时间锚点不清，选择 BA.2.12.1 与 BA.4/5 作为重点检测对象的依据也就随之模糊。

### 无法核实（需补充材料）

补充材料中是否含方法；伦理批准编号与批件覆盖范围；资助来源；参考文献的编号与出处；Figure 1c 的时间窗、国家范围与数据下载日期；D614 与 D614G 究竟用了哪一个；每一处倍数的参照组定义。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Author contributions」「Data availability」「Competing interests」「Ethics」四个板块，说明它对应出版方网页正文，但没有 PDF 的页码与期刊页眉，无法据此判断定稿与接收稿的差异；「Supplementary information」标题重复出现、参考文献只剩标题、正文引文标注全部丢失，均提示转档或排版环节的信息损减。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型，也没有出现预印本、勘误、更正或版本更新的说明。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论。

DeepSeek
