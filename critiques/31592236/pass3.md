# 丹参酮 IIA 减轻广州管圆线虫感染 BALB/c 小鼠的脱髓鞘并促进髓鞘再生（*International Journal of Biological Sciences*，2019）
证据基础：全文（*International Journal of Biological Sciences*，2019；DOI: 10.7150/ijbs.35266，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一处图号指向了另一张图

讨论谈机制的段落里写「Moreover, iNOS expression was down-regulated much more apparently than other cytokines and even reached normal levels (Figure 5D)」。查 Figure 5 的图注，这一张是「TSIIA combined with albendazole contributed to OL proliferation and differentiation」，A 是 O4/Ki67 双标图、B 是双阳细胞百分比——里面没有 iNOS。iNOS 的 mRNA 数据在 Figure 6D（「(D) mRNA expression of iNOS, IL-1β, TNF-α, and IL-6」）。作者在正文里已经引用过一次 Figure 6D（同一节前文写「the increased expression levels of inflammation-related factors iNOS、IL-6、IL-1β 和 TNF-α … decreased obviously after AB combined with TSIIA treatment」并指向 Figure 5D），也就是说这个错误出现了两次而不是一次。对一篇以"iNOS 下降幅度最大"作为机制落脚点的文章，把支撑图指到一张不含该指标的图上，读者按图号核查会直接落空。

### 引物的方向写反了

文末的「Primer sequences for real-time PCR」把全部反向引物写成「Reverse 3'-…-5'」的形式，例如 iNOS 的「Reverse 3'-CATTCCCAAATGTGCTTGTC-5'」。寡核苷酸序列的国际惯例是一律按 5'→3' 书写，反向引物也不例外；写成 3'→5' 会让读者合成出方向相反的序列，等于无法复现。这张表还有两处需要注意：它没有表号（正文写「the specific primer sets listed in Table 1」，而题注只有「Primer sequences for real-time PCR」），也没有给出扩增子长度、退火温度与引物浓度。对一项有十一对引物、十一组 qPCR 数据的研究，引物表是复现的入口，方向写反等于把入口封住。

### g-ratio 的定义与常用定义不同，且没有给单位

正文写「we quantified the g-ratio (axon circumference to myelin circumference)」。g-ratio 的通用定义是轴突直径与纤维（轴突 + 髓鞘）直径之比，用面积开方或直径直接测量；用"周长之比"在数学上与本意接近（同轴圆的周长比等于直径比），但前提是切片中的轴突与纤维都近似为同心圆——在电镜切片中这一前提常常不成立（轴突可呈椭圆、髓鞘可有折叠与裂隙）。文中没有说明是如何从二维图像得到"周长"的（手动描边、阈值分割还是软件拟合），也没有给出测量者是否盲法。同一节报告的「myelin sheath thickness」也没有给单位与测量方式（是（纤维直径−轴突直径）/2，还是直接测内外膜间距）。这些定义上的模糊会直接影响"g-ratio 恢复到对照组水平"这一核心结论的可比性。

### 电镜取材的对象在同一段里从眼球变成了视神经

「Transmission electron microscopy (TEM)」一节写：「After anesthesia, the animals were sacrificed by transcardial perfusion with 4% paraformaldehyde. The eyes were quickly removed and post-fixed overnight in 2.5% glutaraldehyde. Next, the optic nerves were post-fixed in a solution containing 1% osmium tetroxide」。第一句说取下的是眼球，第二句说固定的是视神经——是整只眼球固定后再剥离视神经，还是眼球与视神经分别取材，读者无法判断。若为前者，2.5% 戊二醛对整只眼球（直径数毫米）的渗透深度不足，中央部位的视神经可能固定不良，这会直接影响髓鞘的超微结构测量。方法还写「Resin polymerization was performed at 60 °C for 3 days」，通常树脂聚合为 48 小时或过夜梯度升温，3 天并非不可行但需要说明升温程序。这些细节不影响结论方向，但决定他人能否重复出同样质量的电镜图像。

### 声明性板块几乎全部缺失

正文在「Conclusion」之后只有一份「Abbreviations」，随后直接进入参考文献列表——没有资助声明、没有利益冲突声明、没有作者贡献、没有致谢、没有数据可得性说明，参考文献表也没有「References」这一标题，且只保留条目名称、不含作者、期刊与年份。动物伦理只有一句「The Institutional Animal Care and Use Committee approved all animal procedures」，没有批准编号，也没有 ARRIVE 清单所需的随机化方法、盲法范围、样本量依据、humane endpoint 与剔除记录。对于一项使用活体寄生虫感染、涉及 6 个药物组与一个额外单药组的研究，伦理批号与资助来源不是形式问题：它决定了读者能否核查动物使用数量与研究设计的预先设定。这些板块的缺失也可能来自转档，但文本中连标题都不存在，与"内容为空"是两件事，本批判只能按缺失处理。

### 缩写与命名的内部不一致

「TSIIA」与「TSII-A」两种写法在全文交替出现（方法段写「AB combined with TSII-A」，图注与摘要写「TSIIA」）。地塞米松在正文写作「dexamethasone」，在 Figure 2 的图注里缩写成「De」，而这个缩写没有出现在文末的缩写表中。缩写表以「BCA bicinchoninic」结尾，正文中反复使用的 DAPI、SEM、OPC、EAE、HPLC、LFB（表中已有）、PBS（表中已有）并不齐全，而最常用的「OL」与「OPC」两个概念在表中只列了「OL oligodendrocyte」，没有 OPC。结果一节的标题写成「TSIIA-induced remyelination was not achieved by inhibiting eosinophil infiltration and reducing A. cantonensis but by restraining inflammatory cytokine expression in the brain」，一个标题里塞进两个否定与一个肯定，读者需要读两遍才能确定作者主张的是哪一条。讨论末段还有一处语法残缺：「In accordance with the abovementioned research of the effect of M2 cells on remyelination, it be the reason that AB combined with TSIIA is superior to AB alone」，主语与谓语都不完整。

### 无法核实（需补充材料）

Table 1 的正式表号、扩增子长度与退火温度；反向引物的正确书写方向；g-ratio 的测量方式与测量者盲法；髓鞘厚度的单位与算法；电镜取材究竟是眼球还是视神经；树脂聚合的升温程序；资助来源、利益冲突与作者贡献；动物伦理批准编号；参考文献的作者、期刊与年份。以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，保留了「Abbreviations」板块与图注，但没有 PDF 的页码与卷期页眉，无法据此判断这是出版方定稿还是接收稿；图表失去编号、参考文献表失去标题与作者、正文引文上标全部丢失，均提示转档过程中的信息损减。元数据中没有 peer_reviewed 字段，本文是否经同行评审无法由文本确认。正文没有交代该刊采用的评审类型（开放评审、单盲或其他），也没有出现预印本、勘误、更正或版本更新的说明；考虑到正文两处把 iNOS 数据指向 Figure 5D（实为 Figure 6D），是否已有勘误需要另行核对。通讯作者姓名与单位在文本中未保留，责任作者无法确认。综上，本批判只就已见文本立论。

DeepSeek
