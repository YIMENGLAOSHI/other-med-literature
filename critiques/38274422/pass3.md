# 预测非重症 SARS-CoV-2 感染老年患者谵妄发生率的列线图（Frontiers in Psychiatry，2023）
证据基础：全文（出版社网页全文；DOI: 10.3389/fpsyt.2023.1288948）

## TRIPOD 清单里空着的几格

预测模型报告规范 TRIPOD 要求交代：数据来源与人群、结局定义、候选预测因子、样本量依据、缺失数据处理、模型建立方法、模型性能（区分度与校准度）、最终模型（含完整方程或等价的列线图）、以及预期用途。逐项对照，本文缺四格：样本量依据（无）、缺失数据（全文未提，等于默认完全案例分析）、最终模型方程（只有 Figure 2A 的列线图，没有系数表，无法复算）、以及校准度的量化指标（无 Hosmer-Lemeshow、无校准斜率与截距、无 Brier 评分，只有一句"拟合良好"）。缺第三格的影响最直接：读者拿到一位 82 岁、GFR 70、P-LCR 33% 的患者，只能对着图估分，无法用公式核对。

## 报告了注册号，但注册的时间关系不明

文中给出中国临床试验注册中心号 ChiCTR2200058903，并在方法里写"registered"。这比多数同类论文规范。但注册页面通常记录注册日期与状态，本文没有写注册日期，也没有写是回顾注册还是前瞻注册；研究收治窗口为 2022 年 4 月 19 日至 6 月 6 日，注册号中的年份也为 2022，两者谁先谁后无法从文本判断。对一项以"预测"为目标的前瞻研究，事前注册的意义在于锁定结局定义与变量池，若注册发生在数据收集之后，其约束力就大打折扣。

## 数据可得性声明与实际不符

声明写"The original contributions presented in the study are included in the article/supplementary material, further inquiries can be directed to the corresponding authors"，但全文没有附表、没有补充材料链接、没有去标识化的数据集，也没有给出变量字典。311 例、五十余变量的数据完全可能在不暴露身份的前提下共享，至少应提供列线图背后的系数与基线生存/发生函数。以现在的形态，任何独立团队都无法复现 AUC 0.82 或验证那条校准曲线。声明里"further inquiries"这一句，实际上把可复现性交给了作者的个人意愿。

## 伦理与知情同意的两处薄弱

伦理信息出现两次：方法段写"approved by the Medical Ethics Committee of Shanghai Fourth Hospital (certificate 2022063–001)"，文末伦理声明又写了一遍，措辞重复且语法破碎（"approved by the protocol was reviewed and approved by"）。真正的问题是同意程序：研究对象是住院老年感染者，其中 73 例最终发生谵妄，而谵妄本身就意味着认知与知情能力的波动。文中只写"provided written informed consent before recruitment"，没有说明发生谵妄后由谁继续代表患者、是否有近亲属代理程序、以及撤回同意的途径。对以谵妄为结局的研究，这是必须交代的一项。

## 语言与表格层面的可见错误

"shot s of vaccine"中间多一个空格；"Delirium increased by 0.16 times with each one-year increase in age"把比值比 1.16 读成了"增加 0.16 倍"，正确说法是"每增加一岁，发生谵妄的比值增加 16%"；图题写"none-severe omicron infection""aged hospital patients"，与正文的"non-severe""elderly patients"不一致；讨论里"delivering holistic care with a 'home-like' (H) environment"残留一个无对应的 (H)；Table 2 的置信区间一半用圆括号一半用方括号（"0.98 (0.97, 0.99]"、"1.06 (1.02, 1.10]"），前后不统一；表中的"Treat (%)"是分类变量的行标题，却与连续变量的排版混在一起。这些错误单看都是小事，但 Table 2 是全文核心结果表，括号错误会直接影响读者对区间端点的理解。

## 摘要的年龄写法与 Table 1 的中位数

摘要写"311 patients (131 males, 180 females; age, 75 ± 7 years)"，Table 1 给出的却是两组的中位数与四分位区间（73.00 [69.00, 79.00] 与 84.00 [76.00, 86.00]）。方法段自己规定"变量服从正态时用均数与标准差，否则用中位数与四分位距"，表里既然用了中位数，就说明年龄被判为非正态；摘要再用均数±标准差，与表和方法都不一致。按两组中位数与样本量粗算，加权均值约 75.6，与 75 大致吻合，所以这不是数据错误，而是呈现方式的不统一——但读者会因此以为年龄近似正态，进而误判"每岁增加 16% 风险"这一线性假设在两端是否成立。

## 参考文献与论断的对应关系

文末列 32 条文献，正文的上标编号在抽取文本中全部丢失，因此无法逐句核对。可核的只有一处：引言写"the incidence of delirium among patients with COVID-19 is 11–65%, due to differences in assessment methods and demographic groups studied"，这个区间宽到可以容纳本文的 23.47%，等于说明本文的估计与既有文献并不冲突，但也说明它没有提供更精确的边界。讨论中"Delirium was associated with a lower eGFR"一句同样只给方向不给效应量。

## 图与表的分工

Figure 1 是 LASSO 的交叉验证曲线与系数路径，Figure 2 的五个分图分别是列线图、校准曲线、ROC、60% 子集 ROC 与 DCA。五张图覆盖了预测模型论文的标准配置，但都缺少关键标注：ROC 图上没有标出约登指数对应的切点，DCA 图上没有标出"全部干预"与"全不干预"两条参照线，校准曲线没有标出分组数与平滑方法。图注只写"was used to evaluate"，没有给出任何参数。

## 版本与同行评审状态

所据为出版社网页全文，含摘要、正文、图表、伦理声明、作者贡献与参考文献，但不含投稿、修回、接受日期，也不含审稿人姓名或评审报告。文本未标注文章类型（研究论文或简短报告），仅从结构判断为原创研究。文中没有预印本声明，没有勘误、撤稿或版本更新记录；该刊是否另发过更正，无法核实。是否经过同行评审、评审形式与轮次，均无法从文本确认。作者单位在正文抽取中未出现，按元数据只能定位到"同济大学医学院"层级。文末的出版方声明为期刊统一模板，不构成对本文结论的背书，读者不宜把它当作质量标记。

DeepSeek
