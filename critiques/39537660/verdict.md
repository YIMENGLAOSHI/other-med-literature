# 冠心病合并亚临床甲状腺功能减退患者焦虑和抑郁危险因素的 Logistic 回归分析（*Scientific Reports*，2024）
证据基础：全文（*Scientific Reports*，2024；14: 12627；DOI: 10.1038/s41598-024-62423-6）

## 结论汇总

**三条核心问题**

1. **焦虑/抑郁组的定义重叠（HAMA ≥14 与 HAMD ≥10 是筛查阈值而非诊断标准），且分组方法不透明（第一遍发现，最要害）**：作者用 HAMA/HAMD 量表评分阈值来定义"anxiety group"和"depression group"，但这只是疑似症状的筛查，不是正式诊断。如果有患者同时满足两个阈值，他们被分到哪一组？正文完全没有说明。这种分组不独立的设计违反了 logistic regression 的假设。

2. **logistic regression 中阳性事件数/自变量严重不足（33/9 ≈ 3.7 个 events/variable），OR 值估计极不稳定（第一遍发现，重要）**：anxiety 组只有 33 例阳性事件，模型纳入了约 9 个自变量，远低于经验法则要求的 10-15 events/variable。这会导致 OR 的标准误膨胀、点估计不稳。此外，Table 3 完全没有报告 OR 的 95% CI，也没有 Hosmer-Lemeshow 拟合检验，多重共线性也未处理——TSH 与 fT3/fT4 高度相关。

3. **横断面设计无法支持"独立危险因素"的因果推断（第二遍发现，重要）**：TSH 与焦虑/抑郁的因果方向不确定。慢性应激可通过 HPA 轴上调 TSH（甲状腺功能正常的病态综合征），冠心病本身是 TSH 升高的独立危险因素又增加焦虑/抑郁发生率。作者在 Discussion 中用"independent risk factor"来描述，暗示了因果，但没有纵向证据也没有处理这些混杂路径。

**可信度评级与判断**

评级：**低**。判断：**不可作为临床决策或病因学证据引用；如需引用，只能写作"本研究在 168 例 CHD+SCH 患者的横断面观察中，用 HAMA ≥14 和 HAMD ≥10 阈值定义了 33 例疑似焦虑和 47 例疑似抑郁患者，logistic regression 显示 TSH 与焦虑/抑郁症状存在弱关联，但量表阈值不等于正式诊断、阳性事件数不足以支撑多变量回归、横断面设计无法排除因果倒置和混杂"。**

理由：正向面——选题方向（SCH 与冠心病患者焦虑/抑郁的关联）有临床意义，对 168 例患者的观察是合理规模的单中心研究，统计方法选择了常用的 logistic regression。负向面——焦虑/抑郁的定义方式有问题（量表阈值≠诊断），分组重叠未处理；logistic regression 的事件数严重不足且未报告 95% CI、拟合检验和 VIF；横断面设计无法支持"危险因素"的因果性；摘要和全文存在笔误（social support 重复、n 值矛盾），暴露了撰写质量问题。这些问题使得全文最核心的"TSH 是独立危险因素"这个论断无法被独立证实。

归属仅到院系/医院级。本文只反映该院系/医院产出的文本，不构成对任何个人学术水平的评价。

**无法核实清单**

- 同时满足 HAMA ≥14 和 HAMD ≥10 的患者数量及其分组规则；
- logistic regression 模型的完整 OR + 95% CI；
- Hosmer-Lemeshow 拟合优度检验结果；
- TSH 与 fT3/fT4 的 VIF 值（多重共线性诊断）；
- 正态性检验结果；
- 冠心病的正式诊断标准与严重程度（是否作为混杂因素校正）；
- SCH 诊断的 TSH 具体阈值；
- 伦理批准号；
- 摘要笔误的修正。

**最关键的三条修改建议**

1. **重新定义研究结局并改用更合适的统计方法**：不要用 HAMA/HAMD 阈值来定义独立的"焦虑组/抑郁组"，而是把 HAMA 和 HAMD 评分作为连续变量，用多元线性回归（或 ordinal logistic regression 如果按严重程度分级）来分析 TSH 与焦虑/抑郁症状的关联。或者，如果坚持用 binary 分组，至少报告多少例患者同时满足两个阈值，并明确他们的分组归属。

2. **增加样本量或精简模型**：如果要做 binary logistic regression，建议将每组阳性事件数增加到至少 50 例（anxiety 和 depression 分别收集更多患者）；或者精简模型中的自变量，只保留最有临床意义的变量（TSH、年龄、性别、合并高血压），使 events/variable 比例达到 10 以上。无论如何，必须报告 OR 的 95% CI、Hosmer-Lemeshow 检验和 VIF 值。

3. **诚实承认横断面设计的局限**：把标题中的"risk factors"改为"associated factors"或"correlates"；Discussion 中明确讨论因果倒置的可能性（慢性应激→TSH 升高）和冠心病作为中间变量的路径；将"independent risk factor"改为"independently associated with symptoms of anxiety and depression"。

DeepSeek
