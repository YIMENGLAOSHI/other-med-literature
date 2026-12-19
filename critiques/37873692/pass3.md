# BTRC 作为 ATGL 的 E3 连接酶在肝脂肪变中的作用（*Journal of Molecular Cell Biology*，2024）
证据基础：全文（*Journal of Molecular Cell Biology*，2024；DOI: 10.1093/jmcb/mjad064，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 讨论首段的主语被整段吞掉，读者无法回溯任何一条前人结论

Discussion 中有一串这样的句式连缀：「NAFLD patients with insulin resistance have higher liver steatosis grades and lower ATGL expression levels. reported that adenovirus-mediated hepatic overexpression of ATGL reduced liver TAG levels by 40%–60% in both ob/ob mice and HFD-induced obese mice. In agreement with previous findings, reported that the TAG hydrolase activity was reduced … observed that administering ATGL adenovirus not only reduced hepatic TAG, diacylglycerol, and ceramide contents …」。三处「reported that」「observed that」前面都没有主语，说明原稿中的作者名与上标引文在转档时被剥离，而「In agreement with previous findings」这一句更暴露了问题：它所"同意"的前人结论此刻已无归属。参考文献表只剩 38 条标题、没有作者、没有期刊、没有年份，正文里也没有任何编号锚点。结果是：读者能读到"有文献报告过"，却无法判断是哪一篇、哪一年、在什么模型上。对一篇以"我们发现了新的 E3"为卖点的论文，与既有 COP1 工作的比较恰恰是最需要精确引证的部分，而这段比较的引证链条是断的。这不是文风问题，是论证可核查性的问题。

### 图注的覆盖范围与它名义上描述的图不一致

Figure 3 的图注标题是「BTRC downregulates ATGL protein level」，但该图 A、B 两栏是 STRING 数据库对 RNF7 与 ATGL、SKP1、CUL1、FBW7、BTRC、FBW5 相互作用的预测，与"BTRC 下调 ATGL"无关；真正支持这一标题的是 C 栏的过表达实验。图注以一概全，读者若只看图注会以为 A、B 也是实验证据。Figure 6 的图注则把两个不同实验段塞进一条：A–H 是细胞层面的油红 O、TAG 与甘油，I–L 是在体腺病毒实验，而 I–L 在正文中属于另一个小节标题「BTRC knockdown ameliorates hepatic steatosis in HFD-fed mice」；图注本身没有按实验段分句，误差棒定义、检验方法与 n 在 A–H 与 I–L 之间也没有分别交代。Figure 1 的图注给了每组样本数（「n = 3 samples/group」「n = 11 samples/group」「n = 6 mice/group」），Figure 4D（「various concentrations of OA」）与 Figure 5K（「the indicated plasmids」）却不给 n，也不给浓度梯度具体数值。同一篇文章里图注的完备程度差这么多，说明它没有经过统一的图注规范检查。

### 统计描述不足以复算任何一组比较

「Statistical analysis」一节全文只有两句：「Student's unpaired two-tailed t-test was used to evaluate the statistical significance between two groups; for more than two groups, analysis of variation was used, followed by Fisher's least significant difference test」，以及显著性阈值 P < 0.05。这里有四处需要指出。其一，"analysis of variation" 是 "analysis of variance" 的笔误，虽不影响理解，但出现在方法学的核心句里。其二，Fisher's LSD 在三个及以上组之间做两两比较时不做多重性校正，本文的剂量梯度（多个 OA 浓度、多个时间点）与多组并列（chow/HFD 各时间点）正是 LSD 最容易抬高 I 类错误的场景，而全文没有一处说明比较是预先设定的还是事后的。其三，t 检验被同时用于 IHC 染色定量、western 条带灰度与 qRT-PCR 相对表达三种不同性质的数据，没有说明灰度是如何从图像转成数值的（几张切片、几个视野、是否盲法判读），而 IHC 的定量方法在「Histological analysis of liver tissues」一节里完全没有描述，只写了固定、切片、染色与拍照。其四，未给统计软件与版本，未给任何一组的 n 与自由度，读者无法用手上的数字复算出任何一个 P 值。

### 缩写、命名与单位的内部不统一

基因名在方法部分写成 FB5 与 FB7（引物段），在图注与正文写成 FBW5 与 FBW7，两种写法指同一对象却从未声明等同。TAG 在正文首次出现时展开为 triacylglycerol，Figure 6E 与 Figure 6J 又分别写作「Cellular TAG」「liver TAG level」，单位在方法与图注里都未给出（试剂盒说明里的 mmol/g protein 或 μmol/g liver 均未出现）。「LD」在摘要以外的正文大量使用（lipid droplet），首次定义出现在 Results 而不是摘要。BTRC 与 β-TrCP 两个名称在引言里被并置说明，此后全文只用 BTRC，但在讨论 β-catenin 与 IκBα 的既有文献时又回到 β-TrCP，读者需要自行判定是否为同一蛋白的两种称呼。这些不统一单看都是小事，叠加起来会让不熟悉该通路的读者在"FB5 是否等于 FBW5""β-TrCP 与 BTRC 是何关系"这类基础问题上反复停顿。

### 伦理、数据与补充材料三处都留白

动物实验只写「reviewed and approved by the Animal Ethics Committee of Sun Yat-sen University」，没有批准编号，也没有 ARRIVE 清单所需的随机化、盲法、样本量依据、humane endpoint 与剔除记录。人体样本写「All human samples were collected with patients' consent, and the experiments were approved by the Ethics Committee of Sun Yat-sen University」，同样没有批号，也没有说明是由哪一家附属医院伦理委员会批准、是否取得书面知情、样本是否去标识。数据可得性一项完全缺失：没有数据集编号、没有代码、没有材料（质粒与突变体的获取途径），全文也没有登记号或预注册。正文四处引用 Supplementary Figure S1–S4，但「Supplementary Material」这一标题之下是空的，读者在 PMC 正文 HTML 里拿不到这些图，而 S3（血浆 FFA 与 TAG 无变化）与 S4（第二套在体重复）恰恰是对结论有实质影响的证据。最后，38 条参考文献只剩标题，既无法核对年份也无法核对期刊，这使得"首次""新"这类定位性表述失去了外部比对的基础。

### 无法核实（需补充材料）

参考文献的作者、期刊与年份；正文引用编号与文献表的对应关系；IHC 定量的切片数、视野数与判读方式；「Supplementary Material」下的 S1–S4 图；伦理批准编号与知情同意的具体形式；质粒与点突变体的获取途径；统计软件与版本；各图的确切 n 与误差棒定义。以上均无法从所据文本核实，本批判不作推定。

## 版本与同行评审状态

所据文本为 PMC 正文 HTML 抽取的纯文本，不含出版方 PDF 的页码、期刊页眉页脚与版式信息，因此无法从版式判断这是出版方定稿还是接收稿；文件中「Supplementary Material」标题下为空、参考文献只剩标题、正文引文上标全部丢失，这三处都提示转档过程中的信息损减，而非原稿如此。元数据中没有任何 peer_reviewed 字段记录，本文是否经过同行评审无法据此确认。正文没有交代期刊采用的评审类型（开放评审、单盲或双盲），也没有出现预印本、勘误、更正或版本更新的说明。作者贡献段列出了全部作者的缩写分工，但未给通讯作者与单位标注，读者无法从文本判断责任作者。综合以上，本批判只能就所见文本立论，不对版本状态作进一步推断。

DeepSeek
