# 人肝细胞癌组织中具免疫抑制功能的 FOXP3⁺CD3⁺CD56⁺ 细胞群（*Scientific Reports*，2015）
证据基础：全文（*Scientific Reports*，2015；DOI: 10.1038/srep14757）

## 第三遍：写作、报告规范与可复现性

### 流式百分比报到小数点后三位

摘要与结果把群体比例写成 "5.871 ± 3.553%"、"14.02 ± 6.151%"、"22.76 ± 18.61%"。流式的测定精度受门控位置、补偿矩阵与采集事件数限制，常规报告到 0.1% 已属勉强；三位小数传达的精度在数据里并不存在，而同一篇里 Table 1 的临床变量却用整数（年龄中位 60，范围 36–84）。这种"机器输出直接粘贴"的痕迹还体现在 "n = 9, 8.75 ± 2085 vs 56.70 ± 4.71" 这一句：中间的 "2085" 明显是 20.85 一类数值被打散，读者无法判断该比例到底是 8.75 还是别的数。第二遍与第一遍的论证都依赖这些百分比，数字本身不干净会直接影响复核。

### 表格与图注的英文错误集中在关键处

Table 2 的表头写作 "Overall survial"（应为 survival）；Fig. 5 图注与正文对同一分析的描述用 "equally split into two groups"，但一处的分组变量是"CD3⁺CD56⁺ 中 FOXP3⁺ 百分比"，另一处是"瘤内 FOXP3⁺CD3⁺CD56⁺ 占总 TILs 百分比"，两个变量名在图中只以 (a)(b) 区分，读者极易混淆。文献表第 39 条的起始作者写作 "zBedossa, P."，多出一个字母 z；Author Contributions 写 "designed researc"（缺 h）。这些不属于内容错误，但 Table 2 表头与分组变量的混淆会直接导致读者误引 HR。

### 关键表型结论只有"代表性病人"的散点图

Fig. 3 图注写 "Analyses were repeated with samples from 8–10 HCC patients with similar results. Data from a representative patient is shown." 这一句之后，γδTCR、CD4、CD8、CD45RO、CTLA-4、CD127、CD25、Vα24 八项表型的比较全部以单例流式图呈现，没有 8–10 例的汇总统计，也没有每一例的阳性率范围。唯一给出三例汇总的是 Fig. 3d 的抑制率比较。也就是说，"FOXP3⁺CD3⁺CD56⁺ 细胞表型类似 Treg（CD25⁺CTLA-4⁺CD127⁻）"这一核心描述，其证据形态是"一位病人的一张图"。同一问题出现在 Fig. 4a（"Data from three independent experiments are presented as Mean ± SD"）与 Fig. 4b（"Representative results from one out of three"），两处的呈现标准不一致。

### 表 1 给了临床特征，但缺预后分析最需要的三项

Table 1 有性别、年龄、AFP、HBsAg、HCV、TNM、分化程度，信息量尚可。缺的是：随访中位时长与截尾比例、术后是否接受 TACE 或索拉非尼等辅助治疗、以及肝硬化程度（Child-Pugh 或 Ishak 分期）。这三项在肝癌预后研究中是标准协变量；尤其辅助治疗，若两组分配不均，5.722 的风险比可能反映的是治疗差异而非细胞比例。文中也没有说明 34 例中死亡与复发各多少例，Kaplan-Meier 曲线的阶梯数因此无法评估。

### 补充材料只有一处引用，正文无法自足

正文引用 "Supplementary Table S1" 作为 34 例分组依据（"evenly divided into two groups on the basis of the median value ... (Supplementary Table S1)"），但所据文本中没有该表，也没有补充图清单。读者无法知道每例的分组归属，也无法复算中位数。此外，Fig. 3a 提到的 PBS57 loaded/unloaded mCD1d tetramer（NIH tetramer facility 提供）在正文中没有对应的结果展示，只在方法里出现一次，属列而未用。

### 结论段内一句重复两次

Results 末段在与生存数据相关的两个段落里，出现了逐字相同的句子："The emergence of FOXP3+CD3+CD56+ cells in tumor tissues, therefore, may impose an adverse effect on anti-tumor immunity." 第一次出现在 Fig. 5b 的 KM 描述之后，第二次出现在多变量 HR 之后，中间只隔了三句。这类重复通常是改稿时合并段落留下的痕迹，但它恰好落在全文最重要的推论上，读起来像是同一结论被刻意强调两次，而两次所依据的证据强度并不相同（前者是单因素 KM，后者是 34 例的多变量模型）。

### 伦理与数据可得性都停在最低限度

伦理写 "This study was approved by the Hospital Ethic Review Committee of Peking University People's Hospital and was performed in accordance with the approved ethical standards laid down in the 1964 declaration of Helsinki"，有知情同意的说明（"agreed by the patients with written consent"），但没有伦理批号。数据可得性方面，全文没有数据共享声明，没有流式原始文件（FCS）、没有临床数据库的可用性说明，也没有说明去标识化数据可否向通讯作者索取。2015 年的 *Scientific Reports* 尚未强制数据声明，但对一篇以人源样本流式数据为核心的论文，缺 FCS 文件意味着门控策略无法复核。

### 无法核实（需补充材料）

Supplementary Table S1 的逐例分组；34 例的随访时长、事件数与辅助治疗；各图"代表性病人"之外的 8–10 例汇总数据；流式原始文件与门控策略；伦理批号；mCD1d tetramer 相关结果；Fig. 3a 八项标志的逐例阳性率——以上均无法核实。

## 版本与同行评审状态

元数据中没有 peer_reviewed 字段，本批判不把"已经同行评审"当作既有事实。所据文本是 PDF 抽取形态：含 Nature 系列刊头（www.nature.com/scientificreports）、"received: 30 March 2015 / accepted: 28 August 2015 / Published: 06 October 2015"、作者与双通讯作者信息、Competing financial interests 声明、CC BY 4.0 授权说明，以及从第 1 条到第 44 条的完整文献表。文本内没有评审人意见、没有作者回复、没有 "Peer review file" 或 "Peer Review Information" 小节，也没有编辑姓名。可以确认的时间线是：投稿到接受约五个月，接受到发表约六周。2015 年的 *Scientific Reports* 不公开评审报告，因此评审轮次与评审人身份在本批判可及的文本中无从判断。文中未见预印本声明，未见勘误（Correction）、表达关注或撤稿记录；该刊是否另发过更正，本批判无法确认。是否存在同行评审、以何种形式进行，均无法确认。

DeepSeek
