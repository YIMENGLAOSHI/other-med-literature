# 整合异构体水平 eQTL 的条件基因关联框架 eDESE 发现精神分裂症新易感基因（*eLife*，2022）
证据基础：全文（*eLife*，2022；DOI: 10.7554/elife.70779，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 三点局限的最后一句在"Although the improv"处中断

讨论的局限段列了四条，前三条写得完整，第三条写到一半戛然而止：「Third, the performance of conditional association analysis for fine-mapping can be greatly influenced by the gene orders of entering the analysis. Although the improv」。句子在"the improv"处断开，随后直接进入「In conclusion, in this study, we proposed a new statistical framework …」。这段缺失的文字，从审稿记录中可以看到原貌：作者在回复 Reviewer #3 时写过「Though the improved effective chi-squared test with eDESE can work well in the real data of schizophrenia, integrating some non-conditional fine-mapping methods, such as SuSiE, with eDESE is worth trying」。也就是说，正文丢失的正是"即使在真实数据上表现良好，与 SuSiE 等非条件精细定位方法结合仍值得尝试"这一让步句。这一句恰恰是全文最需要保留的自我限定。它可能是转档时被截断，也可能是原稿遗留，无论哪种，读者看到的是一段在句子中间断开的局限陈述。

### 同一方法在正文与审稿回复里是两个名字

正文通篇称该方法为 eDESE，分为 eDESE:dist、eDESE:gene、eDESE:isoform 三个模型。而在随文附出的审稿回复中，同一方法被写作 MCGA：「MCGA (called eDESE in the revised manuscript) is based on the ECS and DESE」「the normalized intra-module connectivity score of the potential susceptibility genes identified by MCGA_eQTL and MCGA_isoQTL」。作者在回复里明确说明了更名，但正文本体没有任何一句交代这一沿革。对读者而言，这会造成两个具体麻烦：一是若按 MCGA 检索，会落到另一个名字下；二是审稿回复中「MCGA_eQTL 与 MCGA_isoQTL」与正文的「eDESE:gene 与 eDESE:isoform」是否一一对应，需要读者自行推断。更名的说明本可以放在方法或脚注里，一句话即可解决。

### 药物靶点那一节的百分比找不到分母

正书写：「we searched the DrugBank database and found that seven potential susceptibility genes identified by eDESE in total (0.976% for eDESE:dist, 0.632% for eDESE:gene and 0.703% for eDESE:isoform) were the target genes of multiple antipsychotics」。从这三个百分比反推分母：0.976% 对应约 717，0.632% 对应约 1108，0.703% 对应约 854。第三个与 eDESE:isoform 的 854 吻合，前两个却与正文别处给出的 205（eDESE:dist 在全基因组水平识别的基因数）和 633（eDESE:gene 在五个脑区的合并基因数）都对不上。Table 5 只列了 7 个基因的名字（DRD2、ADRA1A、CHRM3、CHRM4、OPRD1、GABRD、CYP2D6）与其被哪些模型识别，没有给出各模型识别基因的总数。读者因此无法判断"7 个中有几个来自哪个模型"，也无法复算那三个百分比。

### 表格把关键信息编码在字形与缩写里

Table 2 用加粗标出五个被优化的脑区，表注写「The font names of the optimized brain regions are bold」——关键结论依赖字体而非数据列，这在黑白打印、屏幕阅读与转档后都会丢失。同一张表的取值只有 Yes/No 两档，却没有给出判断所依据的 p 值或阈值，读者无法知道"Brain-Amygdala 的 isoform 水平 eQTL 判为 No"是差多少。Table 6 的富集 p 值写到 1.62e-11、8.74e-15 这样的精度，而超几何检验的输入只是一个 2×2 表（如 eDESE:dist 的 34 与 279），在这么小的边际下报告十一位有效数字没有意义，反而会给读者一种"极其精确"的错觉。Table 4 则大量使用「-」表示"无富集条目"，与"未分析"无法区分。

### 两个"c"的概念直到回复审稿意见时才被分开

本文中 c 是卡方统计量相关矩阵的指数，取值 1–2，最终定为 1.432。Figure 9 展示的是"卡方统计量的相关系数随效应量的变化"，其中也用了一个 c。作者在回复 Reviewer #3 时写：「We have replaced the expression of c in Figure 9 with c′ to distinguish it from the c for the association test」。也就是说，在这篇稿件的早期版本里，两个不同含义的量共用了同一个符号，区分是在审稿过程中补上的。最终文本里两个符号并存（c 与 c′），但正文对二者的关系只有一句说明，读者若跳读很容易把它们当成同一个参数。这处符号冲突是审稿意见直接促成的修正，也说明初稿在符号体系上没有做过统一检查。

### 数据与代码的可得性只落在"平台可访问"

全文提到「We have implemented eDESE in our integrative platform KGGSEE (http://pmglab.top/kggsee/#/)」，这是本文唯一给出的可复现入口。但正文没有给出：eDESE 的具体版本号或提交哈希、运行所用的参数文件、Supplementary file 1a–1o 的生成脚本、以及把 GWAS 汇总统计与 GTEx v8 的 eQTL 表处理成输入矩阵的中间文件。对一篇方法学论文，读者要复现的核心不是"能不能打开一个网页"，而是"用同样的输入与参数能否得到 739、205、633、854 这四个数"。这四个数在正文中被反复引用，却没有一个可以在不联系作者的情况下复算。资助与利益冲突声明在可见文本中没有出现（相关板块可能在文末排版中被截去），这一点只能记为缺失而不能断定。

### 无法核实（需补充材料）

第三点局限被截断后的完整句子；eDESE 的版本号与运行参数；Supplementary file 1a–1o 的生成脚本；DrugBank 一节三个百分比的分母；Table 2 判断所依据的 p 值；资助与利益冲突声明；Figure 9 中 c′ 与正文 c 的关系说明是否足够。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，除正文外还完整保留了 eLife 的评审记录：Reviewer #1、#2、#3 的意见与作者逐条回复，以及一条「[Editors' note: further revisions were suggested prior to acceptance, as described below.]」的编辑说明，因此可以确认这是一篇经过多轮评审后接收的稿件，评审以编号匿名、回复公开的形式进行，属于该刊的咨询式评审模式。文本没有 PDF 的页码与卷期页眉，无法据此判断定稿与接收稿在排版上的差异；局限段在句子中间中断、讨论中若干上标与公式在转档中丢失，均提示信息损减。元数据中没有 peer_reviewed 字段，但正文自带的评审记录已足以说明其经过同行评审。正文未见预印本、勘误或更正说明。通讯作者与单位在文本中未保留，责任作者无法确认；综合以上，本批判只就已见文本立论。

DeepSeek
