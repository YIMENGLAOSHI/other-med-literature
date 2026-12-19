# 田鼠对日本血吸虫天然抗性的结肠内容物与血清代谢组学分析（*Scientific Reports*，2025）
证据基础：全文（*Scientific Reports*，2025；DOI: 10.1038/s41598-025-91164-z，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 题目里的「抗性」在本研究里从未被测量

文章的核心表型——日本血吸虫在田鼠体内发育阻滞于感染后第 12 天、3–4 周后虫体萎缩死亡——全部来自「Introduction」对既有文献的叙述，没有一句是本实验测得的。本研究实际测量的只有两组动物在两个时间点的代谢峰面积，以及一次用于确认感染成立的 HE 染色（Fig. S1 C–D）。也就是说，「抗性」是作为已知背景被雇用的，而不是作为变量被检验的。缺了这一环，代谢物差异与抗性之间不存在可比对的观察：我们既不知道代谢差异大的个体是否虫荷低，也不知道虫荷相同的个体代谢谱是否仍然不同。凡以「resistance mechanism」为名的结论，在证据链上都缺第一格。

### 「田鼠特异」是集合差，不是交互作用

判断一个反应是否为某物种所特有，正规做法是在「物种 × 感染」的二因素模型里检验交互项；本研究没有拟合任何交互模型，而是先分别算出「感染田鼠 vs 未感染田鼠」与「感染水鼠 vs 未感染水鼠」两张差异列表，再用 Venn 图取差集（Fig. 5E、Fig. 6E）。集合差对两边的检出力极度敏感：水鼠一侧只有 108 个结肠差异代谢物、51 个血清差异代谢物，一旦水鼠的感染反应被低估，其未检出的部分就会整块落入「田鼠特异」的筐里。作者自己在「Discussion」的收尾段落承认「we also speculated the metabolite profile differences might come from physiological differences of the different species」，这句话与摘要中「intrinsic resistance mechanisms」的定位互相拆台：若差异主要来自物种生理，则 232 与 79 描述的是两种啮齿类的基线距离，而不是抗性机制。

### 富集到的通路名字本身就在提示这是外源物而非宿主防御

Fig. 7 与 Fig. 8 报告的通路包括「cocaine addiction」「alcoholism」「taste transduction」「biosynthesis of plant secondary metabolites」「biosynthesis of plant hormones」「biosynthesis of phenylpropanoids」「central carbon metabolism in cancer」。这些是 KEGG 图谱的标签，其被点亮通常意味着输入列表里富含植物次生代谢物、生物碱与药物类化合物。文中被反复点名的橙皮素（hesperetin，FC = 41.8）、新橙皮苷（neohesperidin）、米特拉吉宁（mitragynine）、菝葜皂苷元（sarsasapogenin）与「antibiotic JI-20 A」，正好都是这一类。把它们读成宿主抗虫机制，等于把饲料成分与肠道菌群转化产物误认为免疫效应；而全文没有交代两个物种的饲料配方，也没有设未感染但配对喂养的对照组，因此饮食这一最可能的共同原因既未被测量也未被排除。

### 关键代谢物的每一条因果箭头都是借来的

文章为六个头条代谢物各配了一条机制解释：十九烷酸（FC = 90.9）被归因于「might be mainly related to alterations in the gut microbiota」，但本研究没有做任何菌群测序，这一归因指向的是作者既往工作；甘胆酸被说成「might activate the immune response of M. fortis」，全文没有一项免疫指标；谷胱甘肽升高「could inhibit the development of S. japonicum in M. fortis」，没有任何体外或体内验证；亚精胺与 2-氨基苯甲酸的药理学属性引自其他体系；ABC 转运体一段自己以「but need more experiments to explore」收尾。逐条看，每一个箭头都是推测；把它们串起来，就成了摘要里的「provide new insights into the underlying resistance mechanism」。这不是措辞问题，而是从相关到机制的整体跃迁：整条链上没有一格由本研究的实验锁定。

### 两个时间点无法支撑摘要里的「time-course」

摘要写这些代谢物「might be closely correlated with the time-course of schistosomiasis progression」，结论写「associated with the time course of S. japonicum infection」，而「Sample collection and preparation」一节交代采样只有两个时点：「Colonic contents, blood from the portal vein and liver tissue were collected at 0 and 2 weeks after infection」。两点确定一条直线，不构成「course」；更麻烦的是，作者选的两周恰好是虫体已被清除、肝内病变正在消退的时点，用一个「事后」时点去解释「阻滞发生于第 12 天」的机制，时序上本就错位。若要谈时间进程，至少需要覆盖第 12 天前后的多个取样点与同一动物的纵向随访，而本研究是横断的、破坏性的。

### 六个数十倍的倍数变化更像检测极限处的比值假象

被写进摘要的效应量是：2-氨基苯甲酸 FC = 229.87、6-羟基大豆黄素 FC = 113.94、亚精胺 FC = 92.04、十九烷酸 FC = 90.9（讨论节又写作 90.91）、橙皮素 FC = 41.8、甘胆酸 FC = 40.4。这些数字来自非靶向峰面积比，没有绝对定量、没有按化合物类别配同位素内标（方法节只用 2-氯-L-苯丙氨酸作单一内标）、没有给出任何置信区间或个体值。在每组四到五个样本、且接受 QC 相对标准差 30% 的前提下，数百倍的比值最典型的来源是对照组均值贴近检出限。文章没有排除这一可能，却把六个数字直接当作「indicators」写进摘要，读者很容易把它们理解为生物学效应量。

### 结论的外推超出了任何一个实验

摘要的落点是「identify promising candidates for the use of drugs against schistosomes」，结论节写「facilitated the discovery of promising targets for early diagnosis and anti-schistosome drugs」。全文没有任何一个化合物被拿去作用于血吸虫——没有体外杀虫实验、没有虫体活力测定、没有仓鼠或小鼠的治疗实验，甚至连这些代谢物在田鼠血清中的绝对浓度都没有测。以一株野外来源的田鼠、一个实验室、一次感染批次、单一性别、两个不等剂量的横断比较，支撑「抗血吸虫药物候选」的表述，属于把假设生成包装成假设检验。

### 无法核实（需补充材料）

本文属于哪一级证据——是描述性的代谢谱比较，还是带有交互检验的机制研究——无法从正文判定，因为既没有交互模型，也没有虫荷数据；「田鼠特异」的 232 与 79 是否在独立批次中重现，正文未提任何验证队列；被排除动物的数量与原因（体重差异过大、感染不成功、虫数差异过大）没有计数，无法评估选择偏倚的方向；六个头条代谢物的鉴定依据（标准品保留时间、二级谱匹配分数、同分异构体区分）未列出；「Discussion」引用的大量既往结论是否适用于田鼠，正文只给叙述不给对照数据。这些信息缺失使本文的结论边界无法被读者自行划定。

DeepSeek
