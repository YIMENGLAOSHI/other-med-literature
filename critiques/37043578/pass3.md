# CD34+ 细胞来源的成纤维细胞—巨噬细胞交互通过 OSM–ANGPTL 信号轴驱动肢体缺血恢复（*Science Advances*，2023）
证据基础：全文（*Science Advances*，2023；DOI: 10.1126/sciadv.add2632）

## 第三遍：写作、报告规范与可复现性

### 统计方法段里有一个不可能成立的阈值

Methods 的 “Enrichment analysis” 一节写：“For the GSEA, the R package clusterProfiler (version 3.18.1) was used with a cutoff P value of 0.5.” 0.5 这个阈值等于把一半的随机基因集也算作显著，与全文其余各处 P<0.05 的口径直接冲突，几乎可以肯定是 0.05 的笔误。问题在于这一句之外再没有别的 GSEA 参数（通路集版本、置换次数、归一化方式、FDR 是否计算），读者无法自行纠正；而 Fig 3C、Fig 3F、Fig 4P–R、Fig 7Q 的结论都建立在这套 GSEA/GO 结果上。

### 三个 P 值落在了两张图的交界处

Fig 1 图注先写 “(H to J) Representative images of immunostaining for F4/80 (H), vimentin (VIM) (I), and PDGFRα (J)”，再写 “(K to M) Original fluorescence-activated cell sorting (FACS) plots … n = 4 mice per group”，最后一句却是 “(J) P = 3.5 × 10−6, (K) P = 1.9 × 10−8, and (L) P = 3.7 × 10−8”。这三个 P 值如果对的是 H、I、J，就该写成 H/I/J；如果对的是 K、L、M，那 J 不该出现、M 又缺一个。同一张图里还有一处更实质的缺失：Fig 3M 报告 MHCII+F4/80+ 双阳性细胞“从 7% 升到 34%”，这是“骨髓来源巨噬细胞具抗原提呈功能”的核心证据，图注里没有给 P 值，正文也没有。

### 图注的字母顺序与内容互相打架

Fig 2 图注以 “(U) P = 6.6 × 10−7 and (V) P = 0.000020” 收尾，而 U 与 V 都是免疫荧光图像（ANGPTL2+VIM+ 与 integrin α5β1+CD31+），P 值真正对应的是右侧的量化图，不是这两个面板。Fig 3 图注把基因名 Ciita 写成了 “CIIta”，这类拼写错误出现在 mRNA 列表里，读者按名检索会落空。同一篇里还有一处命名不统一：正文把两群巨噬细胞写作 “Lyve− cluster” 与 “Lyve1+ cluster”，同一句里用了两种基因名写法。

### 伦理表述前后不一致

“Experimental design” 一节写 “Human sample procedures and mice experiments were approved by Peking University Ethics Committee”；“Human clinical samples” 一节写 “approved by the Peking University Third Hospital Biomedical Research Ethics Committee (no. M2021245)”。两处指向不同的机构，前一处没有批号。动物部分只写 “reviewed and approved by the Institutional Animal Care and Use Committee of Peking University Health Science Center”，没有批号、没有批准日期。对一个用了致死照射、骨髓移植、白喉毒素清除与 AAV9 注射的研究，这些是审稿时应该被要求补齐的项。

### 自洽与不自洽各一处，值得分开说

自洽的一处：小鼠四组 scRNA-seq 的质控前后细胞数为 7,568/8,194/7,819/7,907（质控前）与 5,914/6,975/7,064/7,319（质控后），四组质控后相加正好 27,272，与 Fig 1E 标注的 n=27,272 完全一致，说明作者在细胞层面没有随手写数。不自洽的一处：正文写 “Animals were randomized to experimental groups, and no mice were excluded from the experiments”，这句话说的是动物；而同一篇里细胞从 7,568 被筛到 5,914，读者很容易把两个层级的“不剔除”混为一谈。随机化也只有一个动词，没有方法（耳号抽签、体重分层还是笼位随机）。

### 方法可复现性：够用的部分与缺口

够用的是试剂与分析工具：抗体逐条给到货号与克隆（如 F4/80-FITC ab60343、OSMR-PE FAB662P）；CellChat 版本 1.1.3、数据库限定 “Secreted Signaling”、规划路径与函数名逐个列出；iTALK 0.1.0；Monocle 2.18 用 DDRTree；Seurat 3.2.2 给了归一化方法、高变基因数（2,000）、PC 数（40）与分辨率（0.3/0.2/0.1）。缺口是三样：一是没有双细胞检测与环境 RNA 校正的记录，而 “fibroblast-like macrophages”（占巨噬细胞 6.0%）与 “CD34+ 成纤维细胞” 恰好是最容易由双细胞产生的两类；二是聚类分辨率取 0.3、0.2、0.1 的依据没有给（无稳定性分析、无 silhouette）；三是人源样本与鼠源样本是否分别单独聚类、再合并，正文只说 “the same as described for the mouse samples”。

### 术语与行文

“Cd34-CreERT2;R26-DTR/tdTomato (DTR)” 这一命名在首次出现后没有解释为何同时带 DTR 与 tdTomato 两个等位；“CTR” 组被定义为 “Cd34-CreERT2;R26-tdTomato mice treated with DT”，但同一缩写在前文也用于泛指对照，读者需要在两处之间来回确认。Fig 5 那一节的四个段落有三段以 “In addition” 开头，逻辑关系被句首词掩盖。

### 数据可得性

scRNA-seq 全部上传 GEO（GSE215922），这是本文最实的一项承诺；但正文的分析代码、CellChat 的随机种子与置换次数、人源数据的受控访问条件都没有交代。文末的 “All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials” 属套语——按这句话，读者不需要 GSE215922，与上一句自相矛盾。table S8（8 例患者特征）与 table S9（每性别动物数）都在补充材料，正文完全看不到性别构成，而讨论里却有一句 “There seemed no significant difference between different genders in animal models” 的判断，这个判断在正文里没有任何数据支撑点。

### 无法核实（需补充材料）

GSEA 的真实阈值与全部参数；Fig 1 三个 P 值对应的面板；Fig 3M 的检验与 P 值；动物伦理批号；BMT 的嵌合率；AAV9 与中和抗体的靶点抑制效率；双细胞率与环境 RNA 比例；两例人体样本的临床背景（table S8 内容）；性别分层数据（table S9 内容）；分析代码与随机种子——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，正文也没有任何评审历史的交代：既没有 “review history” 链接，也没有主编或审稿人信息段落。所据文本为 PMC/Europe PMC 的 JATS 全文，含完整 Materials and Methods、Acknowledgments、Author contributions、Competing interests 与 Data availability，版式上属出版方版本（正文以 “REFERENCES AND NOTES” 收尾，附 “Figs. S1 to S14, Tables S1 to S10”），不是接收稿。期刊的同行评审类型（单盲、双盲或发表评审报告）在正文中未声明，本批判无法核实。正文未见预印本声明，也未见勘误、更正或版本更新记录；元数据头把年份记为 2023，正文本身没有出现出版日期。

DeepSeek
