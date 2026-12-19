# LensAge：基于深度学习的晶状体生物学年龄及其与年龄相关疾病和死亡率的关联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；14:7126；DOI: 10.1038/s41467-023-42934-8）

## 结论汇总

**三条核心问题**

1. **LensAge本质上是"预测chronological age的好模型"，而非已建立的"生物学年龄"指标（第一遍与第二遍共同发现，最要害）**：在"relatively healthy"训练集上R²=0.89/0.82，说明模型拟合chronological age很好，但这不等于LensAge能独立于chronological age预测健康/疾病/死亡率。LensAge index=LensAge−chronological age的疾病关联OR都是1.03–1.14量级、死亡率HR=1.08，效应量相对较小，正好符合"LensAge index大部分是测量误差，只有小部分是真实生物学差异"的预期。

2. **研究存在反向因果风险——是晶状体加速老化导致疾病，还是疾病加速晶状体老化（第二遍发现，最要害）**：文中的疾病（糖尿病、高血压、老年白内障、冠脉病）本身就会改变晶状体形态，LensAge index与这些疾病的横断面关联无法区分因果方向。文中也没有区分"已患病者"和"新发疾病者"，也没有区分"LensAge测量时已患病"还是"LensAge测量时未患病后来得病"。

3. **"self-monitoring"和"clinically assessing"的应用场景完全没有证据支撑（第二遍发现，重要）**：智能手机照片只有152例（传统裂隙灯有6866例），没有报告智能手机模型的MAE/R²，也没有在实际使用场景（非临床环境、低光照、手抖、不同手机型号）下验证精度。"clinically assessing"需要前瞻性数据证明LensAge index随干预（运动、戒烟）变化，也没有。与现有生物学年龄指标（DNA甲基化时钟、炎症时钟）的头对头比较缺失。

**可信度评级与判断**

评级：**中**。判断：**可作为"晶状体形态与chronological age高度相关、深度学习可精确拟合该相关性"的技术报告引用，但不建议引用其"生物学年龄指标"或"self-monitoring工具"的结论；如需引用，只能写作"该深度学习模型在1990例相对健康个体的晶状体照片上达到R²=0.89、MAE=4.25年的chronological age预测精度，并在3433例general population上观察到LensAge−chronological age差值与年龄相关疾病和全因死亡率存在弱关联，但该关联可能被反向因果和模型精度限制所解释"。**

理由：本文在技术层面做得扎实——四个CNN比较、attention map解释、传统裂隙灯与智能手机两种成像模式、全因死亡率Cox模型、与chronological age的Delong检验，这些方法设计体现了Nature Communications级别的严谨性。数据量（训练集1990、分析集3433、智能手机152）足够支撑模型性能的基本评价。但核心的逻辑缺口在于：把"能精确预测chronological age的模型输出"等同于"生物学年龄"，然后外推出疾病预测和self-monitoring应用——这两个跳跃都缺少实验证据。特别是"反向因果"和"模型精度不足"这两个问题，作者在讨论里没有充分处理，只用"prospective longitudinal studies needed"一笔带过。

**无法核实清单**

- "relatively healthy"的具体排除疾病列表和体格检查异常定义
- 四个CNN模型的超参数、训练脚本、模型权重是否公开
- 参考数据集与分析数据集是否同一批人
- 智能手机模型的MAE、R²及图像质量影响因素分析
- 随访时间框架、失访率、死亡率的事件类型分布
- 疾病区分（已患病vs新诊断）的分析
- 协变量region/occupation/smoking/alcohol的编码方式
- Source Data file的实际内容完整性

**最关键的三条修改建议**

1. **补做前瞻性随访分析以区分因果方向**：将分析数据集中"在LensAge测量时未患病、后来新发疾病"的人群单独分组，检验LensAge index是否预测新发疾病（而不是已存在疾病）。这会大幅提高关联的因果解释力。

2. **在同一队列中与已建立的生物学年龄指标（DNA甲基化、端粒、炎症时钟）做头对头比较**：检验LensAge index相比这些已确立指标的增量预测价值（是否加入LensAge index后AUC/NRI显著提高），同时报告智能手机在独立队列中的MAE/R²验证结果。

3. **明确限制应用场景**：将结论中的"ideal quantitative indicator"改为"promising imaging biomarker candidate"；将"self-monitoring"限定为"future prospective applications"，并明确当前证据仅支持"在传统裂隙灯条件下、相对健康人群中可精确拟合chronological age"。

DeepSeek
