# 肠道菌群产生的三甲基-5-氨基戊酸抑制脂肪酸氧化并加重心肌肥厚（*Nature Communications*，2022）
证据基础：全文（*Nature Communications*，2022；DOI: 10.1038/s41467-022-29060-7）

## 第三遍：写作、报告规范与可复现性

### "model 1"与"model 2"在同一篇文章里指两套不同的协变量

Fig. 1b 图注定义 "model 1 adjusted (blue squares; adjusted for age, sex, smoking, SBP, diabetes, HDL, LDL), or model 2 adjusted (red squares, adjusted for model 1 plus eGFR and NTproBNP)"，Fig. 2f 用的是同一套定义。到了 Fig. 2h，定义变成 "model 1 adjusted (... age, sex, smoking, SBP, diabetes, HDL, LDL, NTproBNP, and eGFR), or model 2 adjusted (red squares, adjusted for model 1 plus TML)"——同一篇文章里，model 1 一会儿不含肾功能与利钠肽，一会儿又包含。正文亦然：TMAVA 的主分析写 model 2 为 "adjustments for eGFR with NTproBNP"，而 Fig. 2h 又把 TML 放进 model 2。读者若要复算任意一个 HR，必须回到每条图注逐字比对协变量表，且仍无法确定"model 2"这个标签对应哪一套。这是报告规范中最不该出现的歧义，因为整篇文章的"独立预测"结论全靠这些模型标签区分。

### 同一张图里并列了两个随访窗

Fig. 2 的 e 面板写 "Kaplan–Meier estimate of 7-year risk"，f 面板却写 "Forest plots indicate the HR (95% CI) for incident (5-year) risk"，图注其余面板（a–d）为 7-year，h 面板又回到 "incident (7-year) risk"。Results 正文在描述 TML 时也只写 "the highest quartile (Q4) presented a significantly increased risk"，未点明是 5 年还是 7 年。84 个月随访在方法节写得很清楚，因此 7 年是主分析窗，5 年这个数字在 Fig. 2f 里没有出处。同一张多面板图混用两个随访窗，会让读者误以为 TML 的 HR 2.14（1.62–2.83）与 TMAVA 的 HR 1.76（1.34–2.34）是同一时间尺度上的可比量。

### 四分位的切点互相重叠，而且不带单位

Results 写 "Q1 ≤ 0.300; Q2 = 0.300–0.472; Q3 = 0.472–0.742; Q4 > 0.742"。0.300 同时属于 Q1 与 Q2，0.472 同时属于 Q2 与 Q3，边界值是开是闭未定义；四个区间没有一个标注单位，而 Fig. 1c–i、Fig. 2 的所有面板都直接使用这些数字。审稿层面这是一处必须回改的地方：一个读者如果拿到原始数据，无法按文中给出的规则把样本唯一地分到四个组。相形之下，补充表 2 被反复引用却未在正文给出任何一列，读者连切点是按全队列算的还是按亚组算的都无法确认。

### 摘要、方法与图注对队列性质给了三种说法

摘要写 "a prospective heart failure cohort (n = 1647)"；Methods 写 "The validation cohort, on the other hand, is a prospective population-based cohort study"；而同一段紧接着说明病例由 "cardiologists from the Tongji Hospital" 诊断入组、对照在同一家医院经冠脉造影筛选。这是一支医院来源的心衰队列，不是 population-based 队列。三者之中，摘要最含糊、方法节最不准确、实际情况最受限。对一篇要把结论推向"公共健康意义"（讨论末段 "could have broad health-related implications"）的文章，队列性质的表述直接决定外部效度的边界，不应用"population-based"这种会被读者按字面理解的词。

### 图注承担了方法节的职责，却漏掉了检验

Fig. 3 一张图囊括 a–q 十七个面板，正文分别只引用了其中若干；图注逐面板给出 n，却不给统计检验（只在末尾统一写 "Statistical significance was evaluated by two-tailed unpaired Student's t test ... or two-tailed nonparametric Mann–Whitney test"），读者无法知道哪一块用了哪个。Fig. 4 的 g 面板（Seahorse 呼吸）与 Fig. 5 的 g 面板同样只给 n=3，未写检验。Fig. 1d、1i 在图注里点明 Mann–Whitney，Fig. 1e、1f、1g、1h 则完全未写检验。误差棒的定义也只在 Fig. 1 与 Fig. 3 的末尾各出现一次 "mean ± SEM"，而方法节的统计段落写的是 "Continuous data are presented as mean ± SD or median (interquartile range)"——同一篇文章里 SD 与 SEM 两种表述并存，且未说明哪些图用哪一种。

### 数据可得性：三个组学只公开了两个

Data availability 与文末的 Data Availability Statement 内容一致："The raw proteomics MS data ... PXD028230 ... The raw metabolomics MS data ... MTBLS3174. Experimental data that support the findings of this study are available from the corresponding authors on reasonable request. Source data are provided with this paper." 蛋白组与代谢组有登录号，脂质组的原始谱图没有；临床队列的个体数据（1647 例的血浆浓度、协变量、随访时间）没有任何去标识数据集，只落在"合理请求"这一弱承诺上。考虑到全文的核心定量结论全部建立在这批队列数据上，而 Source data 通常只覆盖图上的点估计，第三方无法复算 Cox 模型、无法检验比例风险假设、无法重做分层。优点也应记录：蛋白组与代谢组两个登录号是真的，Reporting summary 也明确指向 "Nature Research Reporting Summary"。

### 动物伦理批件分属两个委员会，分工未说明

"Experimental animals" 写 "All protocols for mouse experiments were ... approved by the Ethics Committee of Animal Research, Peking University Health Science Center (LA2011-061 and LA2017004)"；而 TAC 一节另写 "The animal study was approved by the Animal Care and Ethics Committee of Tongji Medical College of Huazhong University of Science and Technology"。同一篇论文的小鼠实验由两个单位的两套批件覆盖，正文没有说明哪些实验在哪一批件下完成、动物是否跨单位转运、两地的饲养与福利标准是否一致。人体侧同样是两套：学习队列经 "Ethics Committee of Beijing TianTan Hospital" 批准，验证队列经 "Ethics Committee of Tongji Medical College" 批准，两处都写了书面知情同意，这部分是清楚的。

### 拼写、量与缩写的几处硬伤

Fig. 4f 图注写 "was calculated with ImagJ"，应为 ImageJ；Results 中 "0.325% (m/v%)" 把百分号与 m/v% 叠写，同一表述在 Fig. 3、Fig. 6 图注重复出现；"TMAVA treatment (m/v%) in the drinking water for 2 weeks" 直接漏掉浓度数值。缩写方面，TMAVA 在摘要首次展开为 "N,N,N-trimethyl-5-aminovaleric acid (TMAVA)"，正文引言再次展开，属于重复定义；γ-BB 在 Results 中先出现 "γ-butyrobetaine (BBOX)" 式的错位括注（"hydroxylation of γ-butyrobetaine (γ-BB) through the γ-butyrobetaine hydroxylase (BBOX)"之后又有 "BBOX and γ-BB" 混用），读者需要自己还原缩写对应关系。此外，标题被 JATS 抽取截断为 "accelerates cardiac hypertro"，正文标题为完整的 "cardiac hypertrophy"，这一处是抽取问题而非原文问题，但提醒读者：本批判所据的元数据头并非出版方排版稿。

### 参考文献表未包含在所据文本中

全文正文的编号引用一直排到 (90)，但所据文本在 "## References" 之后为空，Supplementary information 一节的多个 [SUPPLEMENTARY] 也只是占位标记。这意味着本批判无法核对任何一条编号对应的文献，也无法判断"与 Li 等的结果一致"这类跨研究比较是否引对了对象。这不影响对方法与结论的判断，但限制了"作者是否误引"这一类核查。

### 无法核实（需补充材料）

Fig. 2f 的 5 年随访窗从何而来、与 7 年主分析的关系；四分位切点的计算人群与边界规则；补充表 2 的列结构与随访信息；脂质组原始数据是否另行公开；临床数据申请的具体条件；两套动物伦理批件各自覆盖的实验清单；SD 与 SEM 在各图中的分配；参考文献的完整列表——正文与所据文本均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 字段，故本批判不将其视为已核验的同行评审记录。所据文本是 PMC/Europe PMC 形式的 JATS 全文，含 Methods、图注、致谢、Author contributions、Data availability、Competing interests 与 "Peer review information" 小节，从结构完整度看应接近出版方版本，但抽取过程中标题被截断、参考文献表缺失、补充材料只剩占位标记，因此不能断言与出版方 PDF 逐字一致。关于评审类型：正文明确写 "Nature Communications thanks Christoph Maack, Christoph Reinhardt, and the other, anonymous, reviewer(s) for their contribution to the peer review of this work"，说明该刊对本文采用了署名评审人加匿名评审人的混合形式，但所据文本中没有 "A peer review file is available" 这一类提示，评审报告本身是否公开无法核实。是否存在预印本、勘误、更正或版本更新，正文未提及，本批判无法确认。

DeepSeek
