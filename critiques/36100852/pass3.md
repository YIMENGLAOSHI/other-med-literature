# 焦虑与抑郁症状对老年美国人跌倒相关结局的预测：一项纵向研究（*BMC Geriatrics*，2022）
证据基础：全文（*BMC Geriatrics*，2022;22:749；DOI: 10.1186/s12877-022-03406-8）

## 第三遍：写作、报告规范与可复现性

### 同一组比例在摘要、结果与表格里出现三种说法

摘要写 "About 19% of participants experienced fear of falling but not activity restrictions, and 10% of participants developed activity restrictions in wave 6 (T2)"；Results 写 "About 21% (n = 1353) of participants had fear of falling and 11% (n = 698) had activity restrictions at T2 (Table 1) exclusively"；而 Table 1 的标题是 "Baseline characteristics of participants stratified by fall worry levels at T1"，三组例数为 4513（70.8%）、1215（19.0%）、648（10.2%）。三处指向的时点与比例都不相同：摘要的 19%/10% 与 Table 1 的 T1 比例一致，Results 的 21%/11%（1353/698）与 Table 1 的 1215/648 不符，却又把出处标为 Table 1。同一现象还有抑郁症状的患病率：摘要写 "10 and 13%"，Results 写 "About 10 and 14%"，Discussion 写 "10 and 13%"。这类不一致让读者无法确定基线状态与随访结局各自是多少。

### 参考文献编号与正文所指的作者系统性错位

Background 写 "Only one small cross-sectional study (N = 25) examined the association between anxiety symptoms and fear of falling controlling for depressive symptoms [27]"，而参考文献 27 是 Austin 等关于老年女性跌倒恐惧的纵向研究，Payette 等才是 26。Discussion 有同类问题："Payette et al's study [27]"（应为 26）、"Hull and colleagues found ... [25]"（25 是 Painter，Hull 是 12）、"Painter and colleagues found ... [26]"（26 是 Payette，Painter 是 25）、"Namkee and colleagues [30]"（30 是 Freedman 与 Kasper 的 NHATS 队列概况，Choi 系列在 28 与 29）。Methods 同样错位："the NHATS has collected health information ... [31]"（队列概况是 30，31 是 Luo 等的中国农村 GAD-2 验证），PHQ-2 的切点引 [33]（33 是跌倒恐惧患病率研究，PHQ-2 效度是 32）。这些不是孤立的笔误，而是连续数个编号整体偏移，导致读者按引用回溯会拿到完全不同主题的文献。

### 没有流程图，敏感性分析只给一句话

STROBE 未声明，也未提供清单。样本流转只在文字里给了一次："a total of 6397 participants completed the interviews in both waves ... We excluded 21 beneficiaries who had incomplete data on fear of falling or activity restrictions. Thus, a total of 6376"。wave 5 的原始样本量、两波之间的死亡与流失没有进入任何数字。敏感性分析（排除代理受访者）在正文只有一句 "showed similar results to our earlier analyses"，具体估计值放在 Supplemental Table 1，正文不给任何一个 RRR 与区间。对一个以"稳健性"为卖点的分析，读者需要在正文看到至少两个关键估计的变化方向。

### 表格的自明性不足

Table 1 标题里的 "N = 6202 ~ 6376" 没有解释这个区间指什么（各变量可用例数不同？），表内也不标每个变量的实际 n。性别行有 "399 ((32.8)" 这样的双括号；BMI 只分 "Normal (< 30 kg/m2)" 与 "Obese (≥30 kg/m2)"，没有超重档，也没有缺失档；"Number of chronic illnesses, n (%)" 实际按 0、1–3、4+ 分组，却标成"例数（百分比）"；表注把 IADL 写成 "instrument activities of daily living"（应为 instrumental）。P 值列除年龄外都没有标注所用检验，读者无法判断某个 P 值来自卡方还是 t 检验——而 Methods 恰恰说三组比较用的是两样本 t 检验。

### 术语与措辞把"关联"写成"预测"、把"担忧"写成"跌倒"

摘要 "developed activity restrictions" 暗示新发，但 Table 1 的 10.2% 是基线比例；Results 用 "at T2 (Table 1) exclusively" 这一表述，语义上也无法对应任何一张表。标题的 "fall-related outcomes" 与实际变量（对跌倒的担忧、因担忧而限制活动）不是同一层级的概念，全文没有报告随访期内的跌倒发生率。Discussion 反复使用 "nationally representative" 与 "generalizable"，而分析未加权。这些措辞单独看都可以辩解，合在一起会让只读摘要的读者得到一个比数据更强的印象：美国全国代表性的老年人群中，焦虑可预测跌倒。

### 可复现性：数据公开，但推导变量与代码缺失

值得肯定的是，本文使用的是公开数据（"The data sets analyzed in the current study are publicly available: NHATS (https://www.nhats.org/)"），统计软件与版本明确（"Stata/SE 15.0"），敏感性分析的样本量（N = 5,937）可与 6376−439 对上，说明数字链条是自洽的。缺的是三样：GAD-2/PHQ-2 从 0–3 计分改写为 1–4 计分的具体语法、三级跌倒担忧变量的构建规则（含缺失与"拒绝回答"的处理）、以及全部分析代码。没有这三样，第三方即使拿到 NHATS 数据，也无法复现 6376 与 5937 这两个样本以及四个 RRR。

### 伦理、资助与前置发表

伦理部分写得比较完整：NHATS 经 "Johns Hopkins Bloomberg School of Public Health Institutional Review Board" 批准，受访者签署书面知情同意，本次二次分析被中南大学湘雅护理学院伦理委员会 "deemed exempt from review"，并声明遵循赫尔辛基宣言；不足是没有豁免编号。资助为国家自然科学基金 72004237，明确写 "The funders had no role in the study design, data analysis, interpretation of data, or writing the manuscript"，这一句在同类论文中并不常见，值得肯定。另有一处披露："The abstract was published at the 2021 Xiangya Nursing International Forum (7th) & Jishou University International Forum on Elderly Care and Education Innovation, Jishou, China. (June, 2021)"，即结果曾以会议摘要形式公开，这不是预印本，但属于前置传播，引用时应知晓。

### 无法核实（需补充材料）

wave 5 的原始样本量与两波间流失人数；各变量缺失比例；加权与设计变量是否使用；GAD-2/PHQ-2 计分改写的依据与切点验证；跌倒担忧三分类的构建与缺失处理；分析代码；敏感性分析的具体估计值；伦理豁免编号；会议摘要与本文结果是否完全一致——正文与可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

文本来自出版方 PDF：页眉为 "Luo et al. BMC Geriatrics (2022) 22:749"，页脚标注 "Page x of 8"，首页带 BMC 的开放获取许可声明与 "Received: 11 March 2022 Accepted: 23 August 2022"，可确认读到的是期刊排版后的出版版本。元数据中没有 peer_reviewed 记录，正文也未附审稿意见或编辑决定信；BMC Geriatrics 的评审类型（是否开放评审、报告是否随文发布）在文中没有交代，无法从文本判断。文末的 "Important disclosures to include" 说明摘要曾于 2021 年 6 月的会议报告，但全文未提及预印本、勘误、更正或版本更新。Supplementary Information 只有一份 "Additional file 1: Supplemental Table S1"，通过 DOI 链接提供；是否存在后续更正无法核实。

DeepSeek
