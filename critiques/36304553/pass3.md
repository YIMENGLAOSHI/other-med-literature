# 尸检确诊个体的胸主动脉夹层特征：一项尸检研究（*Frontiers in cardiovascular medicine*，2022）
证据基础：全文（*Frontiers in cardiovascular medicine*，2022；DOI: 10.3389/fcvm.2022.973530，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 摘要、正文与 Table 6 三处的同一个数字互不相等

摘要说高血压"less accompanied hypertension (<50%)"；`Results` 说"only 55.17% (32 in 58 available cases)"；Table 6 首个数据行"History of hypertension* 32 (55.17)"。三处并列，摘要那一个与后两个方向相反。这不是笔误级别的差异：55.17% 恰好略高于半数，而摘要为了维持"低患病率"的叙事，把同一批数据写成了"<50%"。同时 `Results` 用了"only"这个限定词，让 55.17% 读起来仍然偏低。

Table 6 末行"All negative 39 (19.5)"提供了另一半线索：39/200=19.5%，即在全部 200 例中，病史、血压、左室壁厚度、心重、脾动脉、肾小动脉六项高血压指征全为阴性的只有 39 例。换言之，按解剖指标算，81% 的人至少有一项提示高血压。摘要的"<50%"与 Table 6 的 19.5% 放在一起，读者会得到完全相反的印象。

### 时间分段的标签本身写错了，说明全文未做数字校对

原句为"significantly more decedents in the latter decade (149 decedents, 2010–2009) than in the first decade (51 decedents, 1999–2009)"。第一个括号的起止年份倒置（2010–2009），第二个括号与第一个重叠（1999–2009 与 2010–2009 共享 2009）。而纳入期在 `Methods` 写的是"from 1999 to 2019"，跨 21 年，并不是两个十年。

同一段还写"significantly more"，但没有给出任何检验。这类错误集中在同一句话里出现三处，指向的不是偶然笔误，而是全文缺少一次数字与标签的交叉校对：读者无法从这句话复原分组边界，也就无法复算 51 与 149 这两个数。

### 没有样本流，读者无法知道 200 是怎么来的

`Methods` 只有一句"Autopsy reports that listed the primary cause of death as spontaneous rupture of TAD from 1999 to 2019 were reviewed"，"reviewed"了多少份没有说。随后给出排除标准"traumatic, iatrogenic TAD, or for who without a complete autopsy were excluded"，三条各自排除了多少例也没有说。最后直接跳到"Thus, 200 adult cases (≥18 years old)... formed the TAD group"。

STROBE 对横断面与病例对照研究要求的第一张图（筛查数—各步排除数—分析数）在本文完全缺失，Fig. 1 只是两张双瓣主动脉瓣的大体照片。这意味着"200"这个分母既不可核，也无法判断排除标准是否系统性地剔除了某一类人（例如解剖不完整者是否更多来自腐坏尸体或死在家中者，若是，则"到院前死亡"的比例被低估）。

### Table 2 不自明，符号与脚注的对应关系需要反推

表头挤了三组列："Initial symptoms Total (n = 168)n (%) Suspected TAD (n = 18)n (%) IHD$ (hours) Median (IQR) p-value"。"Pain 126 (75) 16 (12.70) 18.67 (6, 42.09) 0.0716*"这一行既是下面四个症状行的合计，又自带一个 P 值，读者无法判断该 P 属于"痛 vs 无痛"还是"痛内部"。脚注以三个独立短句给出（"p-value of intervals between painful deceased and painless deceased."、"p-value of intervals within painful deceased."），与表内 $、*、# 三个符号的对应要读者自己拼。

另有几处具体问题："Cold 8 (4.76)"作为症状名不成立（应为畏寒或寒战）；"Painless"一行下列了"Distention or emesis 7 (4.17)"，但"distention"与嗳气呕吐不是同一类现象；"Suspected TAD (n = 18)n (%)"这一列没有列合计，18 这个数只能由各分行相加得到，而"Headache 0"与"Low back pain 0"两格为 0 时百分比写作 0 而非 0.00，精度不统一。

### 图的图注不足以支撑"代表性"

Fig. 1 的标题是"Representative picture of bicuspid aortic valves."，Fig. 2 是"Aorta of a TAD decedent."。两句都只有对象的名称：没有染色方法、没有放大倍数、没有比例尺、没有说明选自哪一例（年龄、性别、死后间隔）、没有说明从 8 例双瓣畸形中如何挑出这一例。

"Representative"这个词本身就是一个选择声明。八例双瓣畸形、一例 Marfan，如果要说明形态学特征，应当给出全部病例的判读结果与分歧处理方式，而不是一张照片。组织学部分更关键的一句是"MEMA was confirmed in all the available cases to varying grades"——"available"是多少例、varying grades 用的是哪套分级（本文没有引任何分级系统），全部缺失。全文唯一的显微镜下结论，因此无法复核。

### 缩写、术语与变量名在各处换名

`Discussion` 用"hidden coronary heart disease (CHD)"，Table 3 与 Table 4 记的是"Coronary atherosclerosis (%) 45 (22.5) / 99 (16.5)"。冠状动脉粥样硬化与冠心病不是同一个变量，前者是解剖所见，后者是临床诊断。同一段里两个名字交替，读者会以为在做同一个比较。

类似的换名还有：摘要的"Stanford type A deceased"在正文没有任何一句定义分型依据（破口位置、是否累及升主动脉、有无扩展至腹主动脉），只在 Table 3 用"Entry tear"与"Exit tear"的部位间接呈现；"MFS"与"BAV"在 Table 3 直接出现，全称只在 Results 的后半段才给；"TLV/TRV/CTA/CPA/CMA/CAA"六个缩写集中在 Table 4 的一条脚注里，正文在使用 CAA 时才补上全称。有效数字同样混乱：0.8539、0.941、0.0703、0.0208 与<0.0001 混排，Table 1 的年龄分布行给两位小数（10.91、11.43、28.48）而合计行给整数（11、27.5）。

### 数据可得性声明等于没有，伦理与同意链条缺一环

`Data availability statement` 全文是"The original contributions presented in the study are included in the article, further inquiries can be directed to the corresponding author/s"。对一组 20 年的尸检记录，这句话的实际含义是：Table 2 的 168 分母、Table 6 的 58 与 119 两个可评数、Table 4 的 600 例对照构成，读者一个都无法重建。没有去标识化的个体数据表，没有测量原始值，也没有任何统计脚本。

伦理写"This project was approved by the Ethics Committee of Sun Yat-sen University (Approval No. 2019-004)"，覆盖的病例始于 1999 年，早于批件 20 年，文中没有说明追溯适用条款。法医解剖的法律依据（刑事或行政委托）与临床尸检的家属知情同意是两条不同路径，本文一句未提，而这直接决定了样本的代表性——若相当比例的解剖源于办案需要，则"死因有争议"本身就是入样条件。

作者贡献段写"QZ, NZ, and QW analyzed the data. QZ, LQ, BH, and JC discussed the data"，"discussed the data"不是可核查的贡献；LQ 只出现在讨论与撰写两处，设计、采集、分析三处均无。资助列了 81920108021、81901919、202102080092、2020A1515010078 四项，未说明资助方在研究设计或发表决定中的角色（本文无此类角色，但按规范仍应声明）。利益冲突为无。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段；正文未附审稿历史、编辑姓名或评审报告，Frontiers 系列期刊采用何种评审模式（具名评审、交互式评审或单盲）在文本中查不到交代。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的是 DOI 10.3389/fcvm.2022.973530、伦理批号 2019-004 与四项基金号；其余版本信息无法核实。

DeepSeek
