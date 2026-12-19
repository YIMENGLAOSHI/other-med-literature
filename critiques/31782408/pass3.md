# 右美托咪定与羟考酮对肢体缺血再灌注患者的保护作用（*Medical Science Monitor*，2019）
证据基础：全文（*Medical Science Monitor*，2019；DOI: 10.12659/MSM.918261，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 两套时点编号被拼成一个序列，中间缺了给药到充气这一段

`## Experimental protocols` 定义血流动力学时点为「before anesthesia (T0), 1 min before tourniquet inflation (T1), 15 min intervals from the beginning of tourniquet inflation (T2, T3, T4, T5, and T6, respectively), and 1 min after tourniquet deflation (T7)」，生化时点为「before anesthesia (T0) and at 30 min (T8) and 6 h (T9) after tourniquet release」。九个时点被编进同一个 T0–T9 序列，但前八个属于血流动力学、后两个属于生化，两套测量的密度与目的完全不同，共用一个编号体系会让读者误以为它们是同一套随访。

更实际的问题在 T2 至 T6。文中只说「15 min intervals」，没有写出每个时点对应的具体分钟数；按字面推算应为充气后 15、30、45、60、75 分钟，而纳入标准是「tourniquet duration for 60–90 min」，表 1 的止血带时长为 84±6、83±6、84±7 分钟。也就是说，对相当一部分患者，T6 这个时点要么已接近松止血带，要么因止血带提前松开而不存在。文中没有报告每个时点实际有多少例数据、也没有说明缺失如何处理。

另一处空缺在 T0 与 T1 之间。T0 是麻醉前，T1 是充气前 1 分钟，而右美托咪定的负荷量正是在这两个时点之间给予的（「Prior to tourniquet inflation, patients in the Dex group received a loading dose」）。因此 T0 是给药前的基线，T1 是给药后的第一个读数；文中把 T1 与 T0 之间的变化直接解释为药物的即时效应（「HR values in the Dex group measured at T1 ... were significantly lower」），这个解释成立，但读者需要自己从两句分散的描述里拼出「负荷量何时给」这一关键信息。

### 图注不完整，图的编号与正文所指的子图对不上

正文写到「As shown in Figure 2, tourniquet use caused significant increases in MAP in the control group」，而 MAP 对应的是 Figure 2C；同一段前文又用「(Figure 2C)」指过同一张子图。SAP 段落写「(Figure 2B)」，DAP 段落写「(Figure 2D)」，RPP 段落写「(Figure 2E)」，唯独 MAP 这一段用整图编号，读者需要自己找。

Figure 1 的情况更明显。`## Participants` 只写「patients were excluded from the study (Figure 1)」，正文里没有对流程图内容的任何描述；文末的图注「Flowchart of the present study.」夹在一串文献条目之间（其后紧接「Hemodynamic changes among groups. We recorded HR (A), SAP (B), MAP (C), DAP (D), and RPP (E) at the following time points...」），既无图像也无数字。CONSORT 流程图的核心价值在于给出每一层的人数，本文缺失这一层信息，等于把「60 例计划、54 例入组」之间的差额留成空白。

五张图的图注都写「Data are expressed as mean±SD」，而表 2 与表 3 的表头写的是「median (Min, Max)(IQR)」。同一条指标（例如 HR、MDA）在图里是均数±标准差、在表里是中位数与四分位数，读者无法把图上的点与表里的值对上。图注也没有给出每组的 n。

### 表 1 的符号与脚注需要读者自行拼接

表 1 的尿量一行是「474±100」「761±172*」「476±105#」，脚注分两行列在表下：「P<0.05 vs. control;」「P<0.05 vs. dexmedetomidine.」——两个脚注都没有标出对应的符号（* 与 #），读者需要按行内符号出现的顺序反推。这类问题在内科学期刊里属于排版层面，但它发生在一张用来证明「三组基线可比」的表上：读者若把 * 误读成「与右美托咪定组比较」，就会得到相反的结论。

表 1 的可核部分倒是齐的：三组性别 9/9、10/8、9/9，手术类型 ORIF 6/5/5、关节镜 4/5/6、全膝置换 8/8/7，三列相加均为 18，与脚注「n=18 in each group」一致。这说明该表是逐例点出来的，不是拼接的；问题只在表述。

### 术语与符号的混用出现在关键变量上

摘要的第一个句子写「tumor necrosis factor-a (TNF-α)」，同一个缩写在同一句里先用连字符 a、再用希腊字母 α；讨论部分通篇写「TNF-a」，图注写「Plasma TNF-a (A)」，而表 3 的表头写「TNF-α」。同一指标四种写法。

类似的还有：「a2 adrenergic receptor agonist」中的 α2 写成 a2；「H2O2」未做下标；「−80°C」的负号使用全角字符；「P<0.05」在全文没有一处写成「P < 0.05」，与表中「p<0.05」的小写 p 并存；「RPP」在方法段的定义是「HR×SAP (RPP)」，讨论中又重复一次「the rate-pressure product (RPP) (HR×SAP)」，同一缩写被定义两遍。这些不改变结论，但在一篇以血流动力学为主要读数的文章里，符号的不统一会让读者难以判断「TNF-a」与「TNF-α」是否为同一批数据。

### 报告规范未声明，随机化与盲法的执行细节只到「由谁做」这一层

全文没有出现 CONSORT 字样，也没有清单式报告。已做到的部分值得肯定：伦理批号（2018-016-1）、注册号（ChiCTR1800018510）、研究起止时间（September 2018 and May 2019）、随机数的产生者与工具（「A biostatistician, who was independent of data management and statistical analyses, generated random numbers using SPSS17.0 software」）、配药者的隔离（「An anesthesiologist who did not participate in the rest of the study was involved only in preparing and dispensing the study drugs according to the randomization results」）、书面知情同意。这四项在同类单中心研究里并不常见。

缺的部分同样具体：没有区组大小与分层因素（年龄、手术类型、止血带时长都可能影响结局）；没有说明盲法在术后是否被验证（是否询问患者与评估者猜测分组）；没有说明分析集是意向性治疗还是符合方案；没有不良事件表；没有数据可得性声明；没有作者贡献声明。`## Statistical Analysis` 也没有交代缺失值的处理方式，而九个时点的重复测量数据在实际执行中几乎不可能没有缺失。

### 文献引用的定位方式与参考文献表不匹配

正文的引用是叙述式的：「which differs from the findings of Lao」「This result is consistent with a study by Su et al., who found Dex could prevent the incidence of delirium in elderly patients after non-cardiac surgery」，没有任何上标编号。文末的参考文献是一串只有标题的条目，例如「Dexmedetomidine attenuates tourniquet-induced hyperdynamic response in patients undergoing lower limb surgeries: a randomized controlled study」「Dexmedetomidine for prevention of delirium in elderly patients after non-cardiac surgery: A randomised, double-blind, placebo-controlled trial」，没有作者、没有期刊、没有年份卷页。

于是「the findings of Lao」与「a study by Su et al.」这两处都无法定位到具体条目：读者既不能确认 Lao 的研究结论是什么，也不能确认 Su 的那项试验与本文的人群是否可比。本文有多处论点依赖于与既往研究的对照（「This result is consistent with a study by Su et al.」「which differs from the findings of Lao」），这些对照因此在文本内部不可核查。这一段的情形也可能部分来自 HTML 抽取时丢失了作者与刊名，但正文不使用编号引用这一点，是文本自身的写法。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，没有页码也没有期刊页眉页脚，因此无法从版式判断这是出版方定稿还是接收后尚未排版的稿件。正文没有交代期刊的同行评审类型（开放评审、单盲或双盲），也没有致谢审稿人的段落，评审方式无法核实。全文未见预印本标识，未见勘误、更正或版本更新的说明；试验注册号 ChiCTR1800018510 只出现在方法段，正文没有说明注册时间是否早于首例入组。参考文献在文本中仅保留标题，无法据以判断版本或补充材料。上述各项均无法核实。

DeepSeek
