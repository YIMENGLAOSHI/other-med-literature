# 河北省医学生自杀意念流行率及相关因素（*Frontiers in Psychiatry*，2024）
证据基础：全文（*Frontiers in Psychiatry*，2024；DOI: 10.3389/fpsyt.2024.1398668）

## 第一遍：研究方法与统计

### 6643 名医学生的样本仅来自河北省一所大学，外部效度严重受限

Methods 中明确写"All of the participants were in their sophomore, junior year or senior years of medical undergraduate study at a university in Hebei Province, China"。尽管标题写"in medical students of Hebei province"，但实际样本是河北省石家庄市的一所医科大学（即作者单位"河北医科大学"）。河北省至少还有其他医科院校（如河北医科大学第一医院临床医学院、承德医学院、华北理工大学医学院等），但作者没有从这些学校招募。结果"11.5% 自杀意念流行率"和"情感虐待 OR=2.76"无法推广到河北省所有医学生，更无法推广到全国医学生群体。作者在 Discussion 里承认"our sample was from a single medical university, which may limit the generalizability of our findings"——但这个诚实的声明应该放在更显眼的位置（如 Results 末尾或 Limitations 单独段落），而不是藏在 Discussion 中间。

### 自杀意念评估工具 BSSI 的回忆时间窗未明确

文中使用"the Beck Scale for Suicide Ideation (BSSI)"评估自杀意念。BSSI 有明确的回忆时间窗——经典 BSSI 版本询问受试者"过去一周内"的想法，而有些改良版本询问"过去一年"或"终生"。作者在 Methods 里只写"Suicidal ideation was assessed using the Beck Scale for Suicide Ideation (BSSI)"，没有说明：使用的是哪个版本？回忆时间窗是多少？BSSI 的 cut-off score 是多少来判定"有自杀意念"（通常 BSSI ≥ 0 且不是"无自杀意念"的选项，或总分 ≥ 1）？这些参数直接影响 11.5% 这个流行率的解释——如果回忆时间窗是"过去一周"，那 11.5% 意味着每周有 ~760 名医学生有自杀意念；如果是"终生"，那 11.5% 就相对较低了。

### 童年创伤问卷 CTQ-SF 的回忆偏倚

CTQ-SF 是回顾性自我报告问卷，询问受试者回忆童年（通常 16 岁前）是否经历了情感虐待、情感忽视、躯体虐待、躯体忽视、性虐待五种创伤。医学生在填写这类问卷时可能存在两种回忆偏倚：① 因为现在读医学院而对"什么是情感虐待"的认知被医学知识改变了（如知道"父母吵架算不算情感虐待"）；② 有意隐瞒（害怕被精神科诊断或影响学业）。作者没有报告：CTQ-SF 的 cut-off score 如何定义"有童年创伤"（通常 cut-off ≥ 8 for EA）？是否做过社会愿望偏倚检测（如 Marlowe-Crowne Social Desirability Scale）？以及为什么选择在 6 月（期末考试刚结束）这个时间点做调查——期末考试压力会不会影响 BSSI 的报告率？

### 多变量逻辑回归中协变量的选择和多重比较校正

作者的多变量逻辑回归模型同时放入了：年龄、性别、恋爱经历、性格外向/内向、童年创伤五个亚型（EA、EN、PA、PN、SA）、以及过去 12 个月的压力性生活事件。这是一个至少 13–15 个协变量的模型。Nagelkerke R² 是多少？Hosmer-Lemeshow goodness-of-fit 检验结果如何？多重共线性诊断（VIF）有没有做？文中只报告了每个显著变量的 OR 和 95% CI，没有报告模型整体拟合度。此外，"联合效应"分析（CM + stressful life events → OR=5.39）是一个单独的交互项检验吗？还是分四个象限（无 CM+无 SLE、无 CM+有 SLE、有 CM+无 SLE、有 CM+有 SLE）的 dummy coding？两种方式的结果解释完全不同。

### 交叉代表性和响应率缺失

Methods 只写"a total of 6643 medical students were recruited"但没有报告：这 6643 人占河北医科大学二、三、四年级本科生总人数的多少比例？实际有多少人收到了问卷、多少人同意填写、多少人最终完成了所有量表——即 response rate 是多少？如果 response rate 很低（如 10%），那样本的代表性就大打折扣。此外，二年级、三年级、四年级学生分别占多少比例？男女性别比是 2383:4260 = 1:1.79，这个比例是否反映了河北医科大学医学生的真实性别比？

### 无法核实（需补充材料）

BSSI 和 CTQ-SF 的具体版本、回忆时间窗和 cut-off score 定义；压力性生活事件量表 ASLEC 的具体条目和计分方式；多变量逻辑回归模型的 Hosmer-Lemeshow 检验、Nagelkerke R² 和 VIF 值；"联合效应"分析的具体建模方法；样本的 response rate 和年级/性别分布与总体的比较；社会愿望偏倚的检测结果；交叉代表性（为什么选一所大学、为什么在 6 月）的解释——这些决定 11.5% 流行率和 OR 值能否解释的关键信息，正文均未充分提供，本批判无法核实。

DeepSeek
