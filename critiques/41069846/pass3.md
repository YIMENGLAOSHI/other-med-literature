# 以判别式与生成式人工智能优化 5′ UTR 提升 mRNA 翻译效率（*iScience*，2025）

证据基础：全文（*iScience*，2025；DOI 10.1016/j.isci.2025.113544）

## 第三遍：资助缺项、代码托管方式与统计报告的一致性

### 致谢里的基金编号是空的

Acknowledgments 只有一句："This study was supported by grants from the ( and ) and the Scientific and Technological Research Project of ("。括号里没有基金名称，也没有编号，句式在 "of (" 处断掉。这是投稿模板占位符未被替换的痕迹。对一篇声明"可为 mRNA 药物研发提供工具"的文章，资助来源空白不仅是格式问题：读者无法判断是否存在需要声明的商业关联，也无法核对基金合规。Declaration of interests 写 "The authors declare no competing interests."，与此并存显得突兀。

### 代码放在实验室主页而非归档仓库

Data and code availability 写 "All original code has been deposited at http://www.cuilab.cn/utailor/download and is publicly available as of the date of publication"。这是一个实验室网站链接，没有版本号、没有 DOI、没有许可证、没有 GitHub 或 Zenodo 镜像。网页一旦改版或域名失效，代码即不可得。同一节引用四个公开数据集时给了 DOI（s41587-019-0164-5、gr.224964.117、s41467-021-24436-7、cels.2023.10.011），这部分规范；两相对照，自有代码的托管方式明显弱于所依据的外部数据。模型权重、训练好的检查点与数据划分文件均未提供。

### 复现所需的最小信息缺一半

给了的：TensorFlow 2.11、HyperBand 的搜索流程与空间（卷积核数量与尺寸、GRU 输出维度、全连接层数与神经元数、激活函数）、8000 组初始采样、学习率 0.001 与两次衰减规则、MSE 损失、Model Soups 的十模型策略、生成模型的 128 维隐向量与 λ=100。缺的：随机种子、硬件、单次训练耗时、最终选定的超参数取值表、数据划分的样本清单、以及两套（固定长度与可变长度）判别模型的分别性能。没有随机种子，第三方无法复现 0.878 这个数；没有最终超参数表，Table 1 的对比也无法独立重跑。

### 图注的误差棒与检验前后不一致

Fig. 1B、1C 的误差棒是标准差（"calculated from 10 experimental results"），Fig. 3 系列与正文统计段却写 "The data are displayed as Mean ± SEM in other experimental data"。同一篇文章里 SD 与 SEM 混用而未逐图标注，读者无法判断误差棒代表离散度还是均值的精度。检验方法在 Fig. 3 图注里写 "Student's t test (B, D, and E) or one-way ANOVA (G)"，Fig. 3F 没有任何检验说明；Fig. 3E 只写 mRNA 无显著差异，未给 P 值；Fig. 2C 给 "p < 0.0001, Student's t test"，而该处比较的是五组随机抽样、每组 100 条序列的 Hausdorff 距离，以序列为单位做 t 检验会把同一次生成过程产生的相关序列当作独立观测。

### 术语与命名有三处会误导

其一，Table 2 的表头 "TE format" 指 translation efficiency 的格式，而 TE 在核酸领域默认指转座元件，本文又出现在讨论翻译的语境里，极易误读。其二，人 α 珠蛋白 UTR 被缩写为 "HbA"，与糖化血红蛋白的通用缩写冲突。其三，Fig. 2 的损失函数被称为 "RL loss"（强化学习损失），但正文没有给出状态、动作、策略与回报的形式化定义，只说明用预测 MRL 作奖励；称之为"以预测值为奖励的序列优化"更准确。文末还有 "UTR-EFGP plasmid" 的拼写错误（应为 EGFP）。

### 做得规范的两处应当记下

细胞系的来源、支原体检测周期（每六个月）与"均附供应商提供的鉴定报告"写在了 Cell culture 一节，这在计算生物学背景的论文里不常见，是可复现性的加分项。Key resources table 给出了抗体与试剂的货号及 RRID（如 EGFP 抗体的 AB_88 开头编号），Materials availability 也说明未产生新的独特试剂。这些细节说明作者对湿实验部分的可追溯性有意识——问题在于同样的意识没有延伸到代码与资助。

## 版本与同行评审状态

所据为 PMC 全文 HTML 转出的文本，篇首标 DOI 10.1016/j.isci.2025.113544 与 PID，属 *iScience* 在线版本的全文，结构上包含 Summary、Highlights、Results、Discussion、Limitations of the study、Resource availability、STAR★Methods、References 与 Supplemental information，符合该刊的体例。文本内没有收稿、修回、接受或在线发表日期，投稿到发表的时间线无法核实；没有随文公开的评审报告、审稿人名单或轮次信息，同行评审的具体过程无法核实。该刊是否公开评审文件，本文本无法证实。DOI 串含 2025，据此记为 2025 年，确切卷、期、文章编号无法核实。是否曾以预印本发布、发表后有无更正或撤稿，均无法核实。

DeepSeek
