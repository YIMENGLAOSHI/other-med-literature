# 升高的激肽释放酶结合蛋白通过拮抗 AdipoR1 介导的 AMPK 信号诱导肌内脂肪沉积与运动不耐受（*Journal of Cachexia, Sarcopenia and Muscle*，2026）
证据基础：全文（*Journal of Cachexia, Sarcopenia and Muscle*，2026；DOI: 10.1002/jcsm.70261，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 「S」这个前缀在文中同时指补充图和参考文献，读者无法分辨

正文里出现了两类编号：一类是「(Figure S1a,b)」「(Figure S2e–h)」「(Figure S4c)」这样明确写 Figure 的补充图；另一类是裸的「(S1–2)」「(S3–4)」「(S5)」「(S6–7)」「(S8)」「(S9)」。

后者出现在「Myosteatosis—pathological muscle lipid deposition—was induced in 8‐week‐old rats through established HFD (8 weeks) or 20% high‐fructose water (HFru; 16 weeks) protocols (S1–2)」「H‐dock and PPA tools were used for protein‐binding prediction (S3–4)」「This specificity may be attributed to the predominant and broad expression of AdipoR1 in skeletal muscle (S5)」「Adiponectin ... demonstrates well‐established metabolic benefits (S6–7)」「Fenofibrate is a PPAR‐α agonist with broad metabolic and pleiotropic effects (S8)」等处。

从上下文看，(S6–7) 与 (S8) 更像是参考文献编号（讲的是文献已知事实），而 (S5) 更像补充图。同一个前缀在两套体系里通用，读者遇到 (S3–4) 时无法判断该去翻附件还是翻文末。参考文献表用的是另一套编号（条目以作者与题名列出），因此裸 S 编号既不对应补充图也不对应文献表，属于悬空引用。

### 摘要给出的肌肉 TG 数值没有标注月龄，无法与正文和图对应

摘要写「KAL‐TG mice developed myosteatosis (muscle TG [μmol/g]: WT: 54.26 ± 14.56 [95% CI: 38.99–69.54]; KAL‐TG: 85.13 ± 11.53 [95% CI: 73.03–97.24], p < 0.01)」。

正文对应的是 Figure 1e，而该图覆盖 3、6、9、13 月龄四个时间点（「3‐, 6‐, and 9‐month‐old groups, n = 6 each; 13‐month‐old group, n = 3」）。摘要只给一个点估计，没有说是哪一个年龄。考虑到全文的立论是「6 月龄起出现表型」，读者会默认这是 6 月龄；但若实际是 9 月龄或合并值，结论的时点就会改变。

同时，摘要的写法也有内部不一致：它给出了 95 % 置信区间，却没有说明区间是如何计算的（是按 SD 与 n 推算，还是从软件直接输出），而正文图注只写「Data are presented as mean ± standard deviation」。在同一篇文稿里混用 SD 与 CI 而不加说明，会让读者误以为两者可以互换。

### 图注信息量很大，但每张图各自的 n 与统计方法仍需逐条拼凑

这篇论文的图注在同类中算写得详细：Fig. 1 的图注列出了七个面板的样本量（「n = 5」「n = 4」「n = 6 each」「n = 3」），Fig. 3、Fig. 4、Fig. 6 都注明了「Each point represents an individual experiment (n = 3)」，Fig. 7 注明「n = 5」。这一点值得肯定。

问题在于统计方法的归属。图注末尾统一写「*p < 0.05, **p < 0.01 and ***p < 0.001」，但没有说明该面板用的是 t 检验、单因素方差分析还是重复测量方差分析。方法节虽然说「as indicated」，实际图注里并未「indicate」。对含四个组（WT、KAL-TG、KAL-TG + Adi、KAL-TG + Feno）的 Fig. 7 而言，用 t 检验逐对比较与用方差分析加事后检验会给出不同的显著性标记，读者无从判断。

还有一处细节：Fig. 2 的图注写「Triglyceride (TG) content in the gastrocnemius muscle of WT and KAL knockout rats after a high‐fat diet (n = 6) and high‐fructose intake (n = 5)」，而 Fig. 1b 写「Transcription levels of rat liver Serpina4 after high‐fat diet (n = 5) or high‐fructose drinking (n = 4)」。两组实验的样本量在同一批动物上并不一致，文中没有说明是因为取材失败还是分批实验。

### 术语与用词有多处不规范，其中两处影响机制描述

「KAL Binds to AdipoR1 and Inhibits the AMPK Upstream Kinases LKB1 and CaMKK2」一节写「KAL binds to AdipoR1 on the sarcolemmal」——sarcolemmal 是形容词，此处应为 sarcolemma 或 sarcolemmal membrane。同一节的标题与正文都用了「sarcolemmal」作名词。

另一处是「H‐dock and PPA tools were used for protein‐binding prediction」。H‐dock 通常指 HawkDock，PPA 的具体所指不明（可能是 Protein-Protein Affinity 一类工具），两者都没有版本号与参数。分子对接的可重复性高度依赖软件版本、力场与采样次数，只写工具名不足以复现。

蛋白名的大小写也不统一：「AdipoRon」与「adipoRon」在正文中交替出现；「PGC‐1α」与「PGC1α」并用；「NRF1」与「Nrf1」并用（前者为蛋白，后者为基因，混用会让读者分不清测的是 mRNA 还是蛋白）。缩写「HLP」（hyperlipidemia）在正文首次出现时给出，但未列入文末缩写表。

### 数据与代码的可得性没有交代，而本文的原始数据类型相当多样

可见文本没有 Data availability 一节。本文产生的原始数据包括：大鼠与小鼠的免疫印迹膜图、Oil Red O 与 BODIPY 的显微图像、间接测热的代谢笼原始记录、运动耐力试验的逐次数据、以及 qPCR 的 Ct 值。

这些数据的共同特点是「图上只有一个点代表一次实验」——Fig. 3、4、6 的 n = 3 就是三次独立实验的单一数值。在这种情况下，原始膜图与逐次记录的可获得性尤其重要，因为读者需要判断三次实验之间的一致性，而不是只看均值和误差棒。作者只提供了 Supporting Information（正文写「Additional materials and methods are provided in the Supporting Information」），没有说明原始数据是否公开、以何种形式公开。

伦理方面做得较好：「All animal procedures were approved by the Sun Yat‐sen University IACUC (SYSU‐IACUC‐2022‐B0016)」给出了编号，细胞系也交代了 STR 验证与支原体检测，Fig. 8 的示意图标注了 BioRender 制作。这三项在同类论文里常常缺失，此处齐全，应当在批判中被记上一笔正面。

### 无法核实（需补充材料）

裸 S 编号（S1–2、S3–4、S5、S6–7、S8、S9）各自指向补充图还是参考文献；摘要中 54.26 与 85.13 两个肌肉 TG 值对应的月龄；95 % 置信区间的计算方式；每张图面板所用的具体检验；Fig. 1b 与 Fig. 2 样本量不一致的原因；HawkDock 与 PPA 的版本与参数；AdipoRon 与 fenofibrate 的实际剂量与给药时长；原始膜图、代谢笼记录与运动试验数据的存放位置；资助信息与作者贡献。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *Journal of Cachexia, Sarcopenia and Muscle* 2026 年发表版本（DOI: 10.1002/jcsm.70261），文本包含 ABSTRACT（分 Background、Methods、Results、Conclusions）、Introduction、Methods、Results、Discussion、Conflicts of Interest 与 Supporting information，但未标注收稿、接收或修回日期。该刊采用匿名同行评审，正文不公开审稿意见，故无法判断上述剂量互换与统计方法归属问题是否在评审中被提出。全文未提及预印本、勘误或版本更新；可见文本也没有资助信息与作者贡献两节，是否存在于出版版本中无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
