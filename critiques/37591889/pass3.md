# 人瘙痒受体 MRGPRX1 的配体识别与 G 蛋白偶联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；DOI: 10.1038/s41467-023-40705-z）

## 第三遍：写作、报告规范与可复现性

### 受体名在正文与图注里出现了四种拼法

同一篇文本内可以数出：MRGPRX1（正文通用）、MPRGPRX1（"identify the hotspot interactions between MPRGPRX1 and BAM8-22"）、MRGRPX1（"allowed us to investigate both the Gi1 and Gq coupling mechanisms of MRGRPX1"）、以及 Fig. 5 图注的标题"The coupling of MRPGRX1 with Gi1 and Gq"。对照结构也有两种：MRGPRX4 与"MRGPX4"。

对一个基因家族成员众多（MRGPRX1 至 X4、MRGPRE、MRGPRD 等）的领域，受体名的稳定性直接决定检索与比对。Fig. 4c 的通路比对图里把 MRGPRX1 到 MRGPRG 八个成员排成一列，此时正文若把 X4 写成 X，读者可能误读比对的分支关系。

### 图注把 ΔpEC50 说成 EC50，并把二十四个 P 值塞进说明文字

Fig. 2c 的图注写"Effects of different BAM8-22 mutations on BAM8-22 induced Gαi-Gγ dissociation. A bar graph for EC50 was presented."而该面板的纵轴标注是"ΔpEC50"。EC50 与 ΔpEC50 是不同的量（后者是相对野生型的对数效价变化），图注与坐标轴不一致。

同一图注随后以括号形式列出 12 个 ΔpEC50 的 P 值与 12 个 Emax 的 P 值，并注明"from top to bottom of ΔpEC50"。这些数值与柱状图的顺序对应关系依赖读者在纸面上数柱子，而柱子的标签（W13A、W14A、Y17A、R20K、Y21A、K19A…）与 P 值列表并不在同一行。Fig. 2d、Fig. 5d、Fig. 5f 有同样的问题。

另有一处 P 值写法错误：Fig. 5f 图注列出"(P = 0.0003, <0.001, <0.0004, <0.001...)"，"<0.0004"这种写法在统计报告中没有意义（要么给等号，要么给一个标准阈值）。

### 数据可得性声明与已存档的坐标互相矛盾

声明开头是"The data that support this study are available from the corresponding authors upon request."紧接着同一段列出三个 EMDB 编号（EMD-36232、EMD-36229、EMD-36233）与三个 PDB 编号（8JGF、8JGB、8JGG），并列出 Source Data 覆盖的图号（Figs. 1e、2c、2d、2g、3d、3g、4d、5d、5f 及多个补充图）。

既然图谱与坐标都已存档、定量图的源数据也已提供，"available upon request"这一句就与事实相反，且会误导读者以为数据不可得。正确写法应是"坐标与图谱已存于 EMDB／PDB（编号如下），源数据随文提供"。这句话的位置恰在可复现性声明里，属于最不该出错的一句。

值得肯定的是，数据存档本身做得完整：三个复合物各有独立的 EMDB 与 PDB 编号，且 EMDB 与 PDB 编号成对给出，读者可以逐一下载复核密度与模型。这在冷冻电镜论文中已是标准做法，本文执行到位。

### 肽配体的来源、纯度与配制全部缺失

功能实验用到至少五种肽：BAM8-22、CNF-Tx2、γ1-MSH、血红蛋白 β 链片段、P60，以及各自的一系列丙氨酸／赖氨酸突变体。方法节只写了 BRET 的细胞与探针体系，没有写这些肽从何处获得（合成还是商品）、纯度（HPLC 或质谱确认）、溶解与储存条件、浓度校验方式。

这对本文有直接影响：多处结论建立在效价比较上（pEC50 的位移、偏向性判定），而肽的实际含量若有系统偏差，pEC50 就会整体平移。文中还提到"Due to the poor solubility of peptide BAM8-22-R20A, we used BAM8-22-R20K for the activity pairing assays"——一句"poor solubility"就更换了突变类型，但这句没有给出任何一个溶解度数值，也没有说明替换后配对分析的解读是否受影响（R20K 是保守替换，与丙氨酸扫描的设计原则不同）。作者把这一替换写出来是诚实的，但没有量化。

### 数字与上标写法不统一

保守基序的写法在文中有两种：一处是"N7.49P7.50xxY7.53 (N2687.49, P2697.5, Y2727.53)"，括号内把 P7.50 写成了 P7.5；Fig. 4 相关段落里 G.H5.16、G.H5.20、G.S3.01 等通用编号与残基序号（I344、L348、L194）混排，部分行的上标被断行切断（如"F2 3 6.5 5"这类被拆散的字符）。

这类断行来自 PDF 的文本层（两栏排版的字符被拆到多行），不完全是作者的问题；但同一篇里"P2697.5"与"P7.50"的差异是原稿层面的不一致。对以通用编号（Ballesteros–Weinstein）为共同语言的领域，上标位数的不一致会让读者难以把文字与结构图对齐。

## 版本与同行评审状态

元数据中没有 peer_reviewed 记录，评审类型无法据元数据判定。所据文本为出版方 PDF：页眉为"Nature Communications | (2023)14:5004"，页脚为 DOI"https://doi.org/10.1038/s41467-023-40705-z"，首页含 Received 18 February 2023 与 Accepted 8 August 2023 两项日期及"Check for updates"标识，可确认为排版后的出版版本，而非接收稿。由日期可知从投稿到接收近六个月。正文含"Reporting summary"一段，指向 Nature Portfolio Reporting Summary，但该文件不在本文本内，其内容无法核实。正文未提及预印本、勘误或版本更新；由于同一课题组与另一团队先后发表了 MRGPRX1–Gq 结构（本文引用的 PDB 8DWC），是否存在后续的更正或结构再解释，也无法从该 PDF 内确认。期刊的评审形式与评审报告未随文发布，评审过程无法核实。

### 无法核实（需补充材料）

各复合物的局部分辨率与模型验证指标（正文未转述 Supplementary Table 1 的任何数值）；五组肽配体的来源、纯度与浓度校验；R20A 的溶解度数值；两条 BRET 通路的探针灵敏度；被舍弃的 3D 类；CNF-Tx2 两个模式的密度拟合统计；Reporting Summary 的具体条目；是否存在预印本、勘误或结构重解释；同行评审形式与评审报告——正文与可见材料均未提供，本批判无法核实。

DeepSeek
