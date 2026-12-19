# Eva1a 敲除通过损害自噬导致心力衰竭快速发生（*Cell Death & Disease*，2017）
证据基础：全文（*Cell Death & Disease*，2017；DOI: 10.1038/cddis.2017.17）

## 第三遍：写作、报告规范与可复现性

### "(data not shown)"承担了四处否定性或关键性结论

全文至少四处以未展示数据支撑判断：给药后 3 天各组均无胶原沉积 "(data not shown)"；vehicle 处理组之间凋亡比例无差异 "(data not shown)"；rapamycin 改善 EF 与 ANP/BNP "(data not shown)"；胚胎期全身敲除小鼠出生率、存活率与成年心功能均无异常 "(data not shown)"。四处之中，两处是否定性的（"没有纤维化""没有差异"），两处是肯定性的（"药物有效""全身敲除正常"）。否定性结论在缺少数据时尤其危险，因为读者无法判断检验的灵敏度；肯定性结论藏在括号里则让全文最关键的药理证据不可核查。学术写作允许引用未发表数据，但前提是这些数据可应要求提供，而本文连一句"available upon request"都没有。

### 图注把结论写反了

Fig. 3b 的图注是"The ratio of heart weight to body weight (HW/BW) did not significantly differ between Eva1a-deficient mice and the other mice (**P<0.01, n=9)"。一句话内同时出现"无显著差异"与"P<0.01"，且未说明星号对应哪两组比较。图注的功能是让读者在不读正文的情况下看懂图；这里读者读完图注会比不读更困惑。同一篇里 Fig. 3e、3f 的图注写"Analysis of hypertrophy markers Bnp (e) and Anp (f) by qRT-PCR (*P<0.05, **P<0.01, n=5)"，把两个基因的星号档位并排给出，却没有说明哪一个星号属于哪一个基因，也没有区分 n=5 指的是五只动物还是五次技术重复；图注的功能是让读者不必回读正文即可判断比较对象，这里三条信息（分组、星号归属、n 的含义）都缺一条以上。

### 讨论的时间叙事与生存数据相抵

讨论在解释纤维化的段落里写："the results of the ultrasound analysis indicated that the cardiac function of Eva1a-deficient mice had improved at 2 weeks compared with that on day 3. We consider that myocardial fibrosis may be caused by a compensatory response in the heart."可同一篇文章的生存曲线显示 KO 小鼠从给药后第 3 天开始死亡、不到一半活过 28 天。若第 2 周心功能真的改善，死亡曲线就无从解释；若第 2 周的"改善"只是幸存者效应（只有状态较好的个体活到了测量日），那么把纤维化解释为"代偿"就建立在一个偏倚样本上。这一段还有一句"there was decreased fibrosis in the groups with Eva1a; this may be because of the increased collagen degradation or decreased collagen synthesis"，把"Eva1a 表达组纤维化较少"写成了"纤维化减少"，因果与比较方向都被压扁。

### p62 的变化方向在结果与讨论里说了两遍，两遍不一样

结果节的原文是："Sqstm1 expression was lower at the baseline than after tamoxifen treatment, and there were significant differences in the expression levels between the vehicle- and tamoxifen-treated groups (Figures 5a and b)."这句描述的是他莫昔芬处理前后的变化，主语是"处理"而不是"基因型"，并未说明 KO 组相对对照升高。讨论却写"The Lc3b-II/Gapdh level was significantly decreased and the Sqstm1 expression level was significantly increased in Eva1a-deficient mice compared with the other mice"。图 5b 的定量到底比较了哪两组、KO 与对照的 p62 差值有多大，读者只能自行猜测；而 p62 的方向正是"自噬受损"论证的另一半。

### 亚图引用与补充材料编号失序

讨论在 ULK1 一段写 "the levels of total Ulk1 and phosphorylated Ulk1 at Ser555 (activation site) are both decreased in Eva1a-deficient mouse hearts (Figures 6a, e and f)"，而结果节同一批数据写作 "(Figures 6a, d, and e)"。Fig. 6 的亚图从 b 到 g 共六个定量面板，究竟 d、e、f 各自对应 p-Mtor、p-Rps6kb1、Ulk1 中的哪一个，两处说法不同。补充材料在 XML 中只留下五个空的"[SUPPLEMENTARY]"条目，没有任何图注或文件名，正文引用的 S1a、S1b、S2a–c、S3a–e、S4 因此无法与具体文件对应。

### 可复现性：正面项与缺口并存

正面项相当具体：Table 1 给出 Gapdh、Eva1a、Anp、Bnp、β-Mhc、Ctgf、Fibronectin、Collagen I、Collagen III 共九对引物序列；免疫印迹的四个抗体给了货号（Gapdh KM9002、Lc3b SAB4200361、Sqstm1 PM045、Eva1a NB110-74787），其余抗体注明厂商与磷酸化位点；Southern blot 的酶（EcoRV）与探针引物给出；电镜（JEM-1230、60 nm 切片）、超声（Vevo770、1% 异氟烷、三个心动周期平均）、ATP（萤火虫荧光素酶、nmol/mg protein）三项方法写得足以让别人重复；伦理批号 LA 2010-048 明确。缺口是：Southern blot 未给预期片段大小与探针标记方式；Western blot 未给上样量与胶浓度；没有作者贡献声明、没有数据可得性声明、没有利益冲突声明；全文没有缩写表，而 MerCreMer、HW/BW、LW/BW、EF、FS、LVID-d、LVPW-d、TEM、qRT-PCR 反复出现。

### 标题与摘要的措辞

标题用 "rapid development of heart failure"，摘要写"led to cardiomyopathy and death"。全文没有血流动力学测量（无左室压力-容积环、无 dP/dt）、没有血浆 BNP/NT-proBNP、没有肺水肿的组织学定量（只有 LW/BW 一个比值），"heart failure"的依据是 EF 下降、左室扩张与肺水肿比值，属于超声与大体层面的判断，达不到临床上"心力衰竭"的完整定义。摘要另有"leading to the lack of ATP generation"一句，用"leading to"把形态学发现与生化测量绑成因果，前文已说明这一链条缺功能学环节。

### 无法核实（需补充材料）

各图小鼠只数（正文 n 从 3 到 10 不等而统计单位未定义）与存活曲线的事件数；Fig. 6 各亚图与 p-Mtor、p-Rps6kb1、Ulk1 的对应关系（结果节与讨论节写法不同）；rapamycin 救援实验"data not shown"的原始数据；Southern blot 的预期片段大小与探针标记方式；补充材料 S1–S4 的文件名与图注（XML 中只余空条目）；血流动力学或血浆 BNP 数据；数据可得性、作者贡献与利益冲突声明；参考文献条目（抽取文本未含参考文献表）。以上各项均无法从所据文本核实。

## 版本与同行评审状态

本文在 `metadata/papers_北医.jsonl` 中没有 `peer_reviewed` 字段记录，无法据此确认同行评审状态。所据文本为 PMC/Europe PMC 的 JATS 全文，含摘要、结果、讨论、材料与方法、致谢与补充材料条目，但未标明是出版方版本还是接收稿。期刊的评审类型（开放评审、单盲或未声明）在正文中没有任何交代，也无审稿报告或评审历史随文附出。文中未见预印本、勘误或更正的标注；补充材料条目为空，无法判断是否曾更新。以上各项均无法核实，不作推断。

DeepSeek
