# 河北男性工人酒精使用障碍的患病率、危险因素与代谢影响（*Substance Abuse Treatment, Prevention, and Policy*，2025）
证据基础：全文（*Substance Abuse Treatment, Prevention, and Policy*，2025；DOI: 10.1186/s13011-025-00669-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 用饮酒行为去预测由饮酒行为定义的诊断

`## Statistical analysis` 写「Independent variables entered into the model were those found to be significant (P < 0.05) in the univariate analyses, including age, smoking history, physical activity, drinking frequency, alcohol consumption, type of alcohol, GGT, and diastolic blood pressure」。因变量是「problem drinking group」，其定义在 `## Diagnostic criteria for alcohol abuse` 与 `## Diagnostic criteria for alcohol dependence` 两节里被写得清楚：反复过量饮酒造成躯体、心理或社会后果，或同一 12 个月内出现三条以上的失控、渴求、戒断、耐受等。也就是说，诊断本身就由饮酒的频率、量与后果构成。把「饮酒频率」「饮酒量（g/day）」「酒类」放进自变量，等于用诊断标准的一部分去预测诊断。表 5 里「Every day」相对「Once a month」的 OR 为 24.829（9.261–66.567），这个数字不是流行病学发现，而是定义的回声：每天喝酒的人当然更可能满足「反复饮酒造成后果」。真正有信息量的问题是「在饮酒者中，什么区分了符合与不符合诊断」，这需要把饮酒量当作匹配变量或分层变量，而不是当作危险因素。

### 把后果当作预测因子，且漏掉了最强的混杂

同一张表 5 里，「Glutamyl transpeptidase (GGT)」的 OR 为 1.012（1.005–1.019）、「Diastolic blood pressure」为 1.025（1.008–1.041），正文称二者是「significant metabolic predictors of male problem drinking」。GGT 升高是长期饮酒的生物学后果，舒张压升高同样可能是饮酒的下游效应；在横断面数据里把它们放在自变量一侧，方向只能是猜的。与之相对，表 1 显示两组的 BMI 中位数分别为 23.4 与 25.1，表 4 的 Mann-Whitney 检验给出 P<0.001，但 BMI 没有被纳入 logistic 模型。BMI 同时与饮酒量、GGT、血脂、血糖、舒张压相关，把它排除在外，会让 GGT 与舒张压的系数吸收一部分由体脂分布带来的效应，也会让「代谢影响」这一叙事失去最主要的竞争解释。

### 表格里出现了完全分离，模型没有处理

表 5 的「Type of wine」一行写着 β = −15.932、Wald = 0.000、P = 0.999、OR = 0.000、95% CI 上限为空。这不是一个估计，而是完全分离（complete separation）的典型输出：表 2 显示非问题饮酒组有 5 人主要饮葡萄酒，问题饮酒组为 0 人，零单元格使最大似然估计发散，软件只能给出一个趋近于零的伪 OR。遇到这种情形，标准做法是采用 Firth 惩罚似然、或把该类别合并进相邻类别、或直接剔除该变量。文中既没有说明，也没有在表注里提示该行不可解释，读者若照表面引用，会得到一个「喝葡萄酒使患病风险降为零」的荒谬结论。同一模型里饮酒频率被拆成四个哑变量、酒类被拆成四个哑变量，与连续的饮酒量（g/day）同时进入，共线性没有任何诊断（无 VIF、无相关矩阵），而频率与量在临床上本就高度相关。模型也没有报告拟合优度（Hosmer–Lemeshow）、判别力（AUC）或解释方差，读者无法判断这八个变量合起来解释了多少。

### 「患病率」没有分母，也没有点估计

标题与摘要用的是 prevalence，`## Subjects` 写「A total of 1058 cases were initially screened」，排除标准第二条是「female workers」，第一条是「individuals who consumed alcohol less than once a year (non-drinkers)」。把非饮酒者排除之后，剩下来的 665 人全部是饮酒者，326/665 这个比例是「饮酒者中符合 AUD 诊断的比例」，不是「男性工人中 AUD 的患病率」。全文从头到尾没有给出一个患病率数字及其 95% 置信区间，也没有给出 1058 人被逐条排除后的人数分解——女性多少、非饮酒者多少、重性精神病多少、拒访多少。没有这份分解，读者既算不出目标人群的分母，也判断不了应答率与选择偏倚的方向。`## Sample size calculation` 用 P=0.15、d=0.04 算出 307 例，并说 665 例「considered sufficient」，但这个计算对应的是「患病率估计」，而实际分析的对象是「饮酒者内部的两组比较」，两者不是同一个抽样问题。

### 量表的分界值与异常率对不上

表 3 给出的异常率是：抑郁症状（CESD ≥ 16）11.5% 与 15.3%，焦虑症状（SAS ≥ 50）1.2% 与 1.5%，睡眠差（PSQI > 7）3.8% 与 9.8%。`## Assessment of depression and anxiety` 对 SAS 的描述是「The demarcation is divided into 50 points」，对 CESD 是「The demarcation is divided into 16 points」，对 PSQI 是「Demarcation is divided into 7 points」。问题在于 SAS 的 50 分界通常指标准分（粗分乘以 1.25 后的整数部分），若直接以粗分对照 50 分，绝大多数人都会被判为正常——这与本文 1.4% 的总异常率吻合，而与同类职业人群中常见的焦虑检出率相差一个量级。同样的疑问适用于 PSQI：一个 665 人的在职男性样本里只有 6.8% 睡眠质量差，明显低于一般人群，提示量表施测或计分环节可能存在问题。文中没有给出任何一种量表的计分转换规则、缺失条目处理方式，也没有报告量表的内部一致性。

### 多组比较没有校正，作者自己也知道

`## Discussion` 的局限段落写「we conducted multiple statistical comparisons, which could inflate the probability of a Type I error. Although many of our findings were highly significant (P < 0.001), future studies should consider applying corrections for multiple testing」。这段承认是诚实的，但承认不能替代执行。表 1、表 2、表 3、表 4 合计约三十个检验，其中处于边界的是 AST（P = 0.052）、HDL（P = 0.066）、肌酐（P = 0.074）、收缩压（P = 0.144），这些被正确地判为不显著；但 ALT（P = 0.004）、尿酸（P = 0.002）、总胆固醇（P<0.001）等在 Bonferroni 校正后是否仍然显著，文中没有算。更重要的是，三十个检验里挑出显著者再进入 logistic 模型，等于把多重比较的后果带进了多变量模型：进入模型的八个变量本身就是「在单变量里赢过 0.05」的筛选结果，其后的 OR 与 CI 都偏窄。

### 无法核实（需补充材料）

本文抽取文本保留了 `##` 级标题，但 Table 1 至 Table 5 的列头与单位说明不完整，下列信息缺失：1058 人筛除到 665 人的逐条人数；各企业的受邀人数与参与率；饮酒量的采集方式（过去一年平均、还是最近一次饮酒）与「g/day」的折算依据；SAS 与 PSQI 的计分转换与缺失处理；量表的信度系数；logistic 模型的完整变量清单（年龄与体力活动是否以连续或分类形式进入）、共线性诊断、拟合优度与 AUC；「Type of wine」这一类别的处理方式。以上均无法从正文核实。

DeepSeek
