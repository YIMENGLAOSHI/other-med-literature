# m6A 依赖的 IGF2BP3/MCM5/Notch 轴调控部分上皮-间质转化并促进肺腺癌转移（*Advanced Science*，2023）
证据基础：全文（*Advanced Science*，2023；DOI: 10.1002/advs.202206744，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 数据可得性声明列的是本文没有产生的数据

「Data Availability」一节写：「The raw data and processed data of single-cell RNA-sequencing data and single-cell VDJ-sequencing data were deposited in the Gene Expression Omnibus (GEO) database under accession code GSE167036. The raw data and processed data of spatial transcriptomic data generated in this study were deposited in the Gene Expression Omnibus (GEO) database under accession code GSE190811」。这两句话说的都是"本研究产生的单细胞转录组、单细胞 VDJ 测序与空间转录组数据"——但正文的全部实验里没有一项是本文自己做的单细胞测序或空间转录组：Figure 1E 的 scRNA-seq 来自公共数据（文献 24、25），Figure S1A 的 CancerSEA 也是公共资源。相反，本文真正产生的高通量数据是 METTL3 敲低 A549 细胞的 RNA-seq，其编号 GSE211425 写在「RNA Sequencing and Analysis」一节里，却不在数据可得性声明中。同一节末尾还并列着两条互相矛盾的表述：一条说「Source data are provided in this paper as a Source data file」，另一条说「The data that support the findings of this study are available on request from the corresponding author. The data are not publicly available due to privacy or ethical restrictions」。这多半是从另一篇论文的模板拼接而来，但它出现在一篇以高通量数据为核心证据的文章里，读者无法据此找到任何一组原始数据。

### 参考文献里有一篇已撤稿的论文被当作机制依据引用

参考文献第 12 条是「Jin D., Guo J., Wu Y., Du J., Yang L., Wang X., Di W., Hu B., An J., Kong L., Pan L., Su G., J. Hematol. Oncol. 2019, 12, 135.」，条目末尾带有「[Retracted]」标记。这条文献被引在引言「the importance of m6A during tumor metastasis is controversial as m6A modulators ... can cause opposite outcomes」与讨论「many studies have shown dual roles of m6A editing in tumor development and progression」这两处，用来支撑"m6A 的双向作用"这一前提。撤稿标记在出版方的页面上是公开的，但作者既没有在正文中注明，也没有替换为其他证据。以一篇已撤稿的论文为"双向作用"这一立论前提背书，虽不直接影响本文的实验，但削弱了引言与讨论的证据基础——尤其当这条前提是本文选择"reader 而非 writer"这一策略的出发点时。

### 一个伦理批号要覆盖四家医院、五个来源的样本

「Tumor Specimens and Blood Samples from Patients」列出了多个来源：「Tumor specimens of lung cancer patients diagnosed at the Sun Yat-Sen University Cancer Center were obtained as described in our previous reports」「LUAD subject data and clinical samples were collected from the Integrated Traditional Chinese and Western Medicine Hospital of Southern Medical University」「Matched primary or metastatic samples were obtained from the Jiangmen Central Hospital affiliated to Sun Yat-sen University」「Peripheral blood samples were obtained from 9 metastatic LUAD patients diagnosed in The First Affiliated Hospital of Sun Yat-sen University」。而全文只给了一个批号：「The approval number for human participants was Zhongshan Medical Ethics [2019] No. 026」，另有一句「The study was approved by the Medical Ethics Committee of the Sun Yat-Sen University」。四家医院、五个来源的样本由一家医学院的伦理委员会统一批准，在程序上通常需要各机构的伦理备案或互认说明；本文没有交代。此外，「as described in our previous reports」把标本采集与伦理授权的细节外包给了两篇旧文（文献 52、53），读者若要核查这批标本的知情同意，必须另找两篇文献。

### 单位、术语与图注的校对问题

「Tumor Xenografts In Vivo」写「Subcutaneous tumors and lung tissues were resected, sectioned (5 mm in thickness) and histologically examined by H&E staining」——石蜡切片厚度应为微米级，5 mm 是不可能的；同一节前文写「1 × 10^6 cells suspended in 100 µL sterile PBS」，体积与细胞量匹配，但未说明是否使用基质胶。方法里把 dCas13b-ALKBH5 系统称为「dm6A CRISPR system」，字面是"去 m6A"，缩写成 dm6A 容易被读成另一种修饰（5-甲基胞嘧啶衍生的 dm5C 类命名）；同一节只说该质粒由他人赠予，没有给出靶向 MCM5 的 gRNA 序列，而 CRISPR 敲除用的 sgRNA 序列（sgIGF2BP3、sgMCM5）倒是给了。图注的统计描述统一写「two-tailed Student's t-test」，而 Figure 7 的图注写「t-test (A) and (B) or chi-squared test (E)」，「(A) and (B)」这一写法本身语法不成立。Figure 2 的图注重复出现两次（正文段落与图注块各一次），Figure 1、3、4、5、6 同样如此，全文的图注实际被排了两遍。

### 写作层面的两处自相矛盾

结论部分写「It might be more feasible to develop p-EMT-targeting anti-cancer strategies than those directly targeting EMT」，而在讨论末段又写「targeting m6A modification through inhibiting IGF2BP3 may represent a potentially valuable therapeutic strategy」。前者主张"靶向 p-EMT 状态"，后者主张"靶向 reader 蛋白"，两者不是同一层次的干预，却被并列为本文的转化出口，读者不清楚作者推荐的是哪一种。另一处是 Figure 7 相关分析的表述：「81.8% and 96% of the samples immunostained with strong expression of IGF2BP3, respectively, presented high levels of MCM5 and NICD1」——"96%"这个数字在 50 例的队列里意味着分母不超过 25，而正文把它与 81.8%、11.1%、37.5% 并列，四个百分比的分母各不相同却都写成"of the samples"，语法上掩盖了分母差异。

### 无法核实（需补充材料）

GSE167036 与 GSE190811 与本研究的实际关系（本文未产生这两类数据）；GSE211425 的样本信息与分析代码；各来源样本的伦理备案与知情同意；dCas13b-ALKBH5 靶向 MCM5 的 gRNA 序列；切片厚度、基质胶使用与细胞接种量；99 例队列的随访与删失；Figure 7E 的完整四格表。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Data Availability Statement」「Study Approval」「Statistical Analysis」「Author Contributions」「Acknowledgements」等板块，说明它对应出版方网页正文，但没有 PDF 的页码与卷期页眉，无法据此判断定稿与接收稿的差异；图注在正文中重复出现两次、参考文献保留完整作者与 DOI，说明这份抽取保留了较多的出版方排版信息。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型，也没有出现预印本、勘误、更正或版本更新的说明，但参考文献中一条带「[Retracted]」标记的文献提示出版方已在页面上做过标记，本文自身是否被更正需另行核对。通讯作者姓名在作者贡献中可见，邮箱在文本中被隐去，责任作者的具体单位无法从文本确认。综上，本批判只就已见文本立论。

DeepSeek
