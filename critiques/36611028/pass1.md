# Omicron BA.2 感染后的抗体应答与交叉中和（*Signal Transduction and Targeted Therapy*，2023）
证据基础：全文（*Signal Transduction and Targeted Therapy*，2023；DOI: 10.1038/s41392-022-01305-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两批样本（31 人与 43 人）的关系没有交代

正文里出现了两个招募陈述。第一处：「we enrolled 31 volunteers confirmed as Omicron BA.2 cases via genome sequencing … 14 were fully vaccinated … 13 had received the third dose … and four were unvaccinated」，配套 Figure 1a、1b 的图注（n = 4 / 14 / 13）。第二处：「We further enrolled 43 volunteers and divided them into three groups」，配套 Figure 1e–h 的图注（n = 6 / 17 / 20）。两批人分别对应"感染后 3 天内"的急性期血清与"首次 PCR 阳性后第 28 天以后"的恢复期血清。问题在于，全文没有一句话说明这 43 人与那 31 人是什么关系：是 31 人中的一部分随访到了第 28 天、另外补招了一些，还是完全独立的两批？如果是前者，同一位受试者的急性期与恢复期数据被分别放进不同的图与不同的组，做倍数比较时会出现同一批人被重复计入；如果是后者，两批人的招募时间、病毒流行株与接种背景是否可比也没有交代。对一篇只有 74 人次血清、却要给出十余个"下降几倍""升高几倍"的字母，这一点不是细节。

### 统计只写了检验的名字，没有写比较的结构

Figure 1 的图注写：「Data were analyzed by performing a Kruskal–Wallis comparisons test (a, b). P values were calculated using two-tailed Wilcoxon signed-rank tests of paired samples (g–j)」。这里有三个问题。其一，Kruskal–Wallis 是三组及以上的整体检验，拒绝原假设之后必须做事后两两比较并校正，图注没有说用了哪一种事后检验（Dunn、Conover 还是别的），也没有说是否校正。其二，(a)、(b) 里未接种组只有 4 人，与 14 人、13 人的两组做秩和检验，最小可能 P 值受 n=4 限制，图注却只用星号分级，读者无法判断星号背后是 P=0.03 还是 P=0.2。其三，(g)–(j) 用配对符号秩检验，这在"同一份血清测多个变异株"的情形下是对的，但同一份血清被用于多个两两比较（BA.2 对 BA.4/5、BA.2 对 BA.2.12.1、BA.2 对 D614、对 Beta、对 Delta），全文没有做多重性校正；而正文的核心结论恰恰是一串倍数比较（2.9 倍、2.6 倍、5.7 倍、6.25 倍、2.7 倍、3.8 倍……），每一个都来自一次独立的配对检验。

### 假病毒中和实验的关键参数一个都没有给

这是全文证据的基础实验，但正文没有方法节，图注也只有一句「Neutralizing abilities were detected by incubating serially diluted serum samples with pseudotyped SARS-CoV-2 variants (BA.2, D614, and Delta), and the NT50 was calculated by measuring the luciferase activity of infected hACE2-293T cells」。缺的信息包括：血清的起始稀释度与稀释梯度（几倍起、几步、是否连续稀释）；NT50 的定义（50% 抑制对应的稀释度，还是相对某一对照孔的百分比）；"检测限"这条虚线是如何算出来的（最低稀释度？还是某一固定的抑制率？）；假病毒的骨架（HIV-1、VSV 还是鼠白血病病毒）与包装方式；感染复数、孵育时间与 luciferase 读数的归一化方式；每次实验的技术重复数与独立实验次数（图注只写「biological duplicates」）；血清是否热灭活、是否去除交叉反应抗体。对中和试验而言，起始稀释度与 NT50 算法直接决定"检测限"与"低于检测限"的比例，而本文多处结论依赖"未接种组只有 1/4 可检出"这样的计数。

### 采血时间、接种间隔与人群特征全部缺失

全文关于受试者的信息只有三组人数与接种剂次。没有采血距最后一剂疫苗的间隔（这是解释中和滴度最强的变量之一）；没有年龄、性别、基础疾病与体质量指数；没有感染后的症状严重程度与是否住院；没有说明"两剂"与"三剂"之间的间隔；没有说明急性期样本是在"首次 PCR 阳性后 3 天内"的哪一天采集（第 1 天与第 3 天的滴度可能不同）；恢复期样本写"after day 28"，但没有给出中位数与范围。Delta 康复者一侧同样只有「26 patients with COVID-19 during the Delta pandemic, May–June 2021, in Guangzhou」，11 人接种过、15 人未接种，其余信息一概没有。在这样的描述下，组间滴度差异可以被接种间隔、感染距采血时间、年龄构成中的任何一个解释，而作者在正文里把它们全部归因于"疫苗剂次"与"变异株的免疫逃逸"。

### 测序确认的范围没有说明

正文两次写「confirmed as Omicron BA.2 cases via genome sequencing performed by the Centers for Disease Control (CDC, Shenzhen)」与「All cases were confirmed via sequencing performed by the CDC, Shenzhen」。读者会以为全部 74 人次都做了全基因组测序，但后文讨论 BA.2.12.1 与 BA.4/5 的流行时又引用 GISAID 的频率数据，说明采样期内本地已出现其他亚型。若只对部分样本做了测序、其余按 PCR 阳性加当时流行株推断，那么"BA.2 突破感染"这一标签在部分受试者身上只是推测；这会直接影响"BA.2 感染者血清对 BA.2 的中和滴度"这一基准值。文中没有给出测序成功的样本数、测序覆盖度与亚型判定标准。

### 无法核实（需补充材料）

31 人与 43 人的重叠情况；每人的采血日期与距最后一剂疫苗的间隔；年龄、性别、基础疾病与症状严重程度；测序确认的样本比例与判定标准；假病毒骨架、感染复数、起始稀释度、NT50 算法与检测限定义；每个样本的技术重复与独立实验次数；是否热灭活血清；Kruskal–Wallis 的事后检验方法与多重校正；倍数变化的置信区间；GISAID 频率分析的时间窗与国家范围。以上正文与图注均未提供（本文为研究快报体裁，无独立方法节），本批判无法核实。

DeepSeek
