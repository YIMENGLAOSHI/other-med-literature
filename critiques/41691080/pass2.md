# Kinic 指数：面向肝细胞癌的 AI 预测模型与多靶点药物发现框架（*npj Precision Oncology*，2026）
证据基础：全文（*npj Precision Oncology*，2026；DOI: 10.1038/s41698-026-01324-1）

## 第二遍：证据强度与结论边界

### 预测性能只到"中等"，而比较对象缺席

1 年、2 年、3 年 AUC 在训练集为 0.725、0.698、0.687，在所谓验证集为 0.710、0.668、0.672；nomogram 的时间依赖 AUC 为 0.660、0.707、0.704。这个量级在 HCC 预后模型里属于常见水平，谈不上"高准确"。真正决定它有没有增量的是与基线模型的头对头比较——"年龄 + 分期 + AFP + 治疗方式"这一套临床变量的 C-index 是多少？文中没有。DCA 只说 "can provide greater clinical benefit of KinicI than other predictors"，没给净收益数值，也没给阈值概率范围，读者无法判断"other predictors"指谁。

### "独立预后因子"的强度被量纲掏空

HR 5.140 与 4.134 都以 KinicI 每变化一个单位表述，而这个单位的实际跨度没有交代，也没有置信区间。风险比 4 以上在一个预后模型中意味着评分几乎可以单独决定结局，这与 AUC 0.66–0.73 并不自洽。两者放在一起看，更可能说明评分被压缩在一个很窄的数值区间里，HR 的绝对大小因而不可解释。

### 外部验证的名与实

"cross-validation and external validation in the OPE000321 cohort confirmed the robustness"这句写在讨论第一段。但按第一遍所引 Methods，OPE000321 参与了 101 个配置的选择。既然用来挑模型，它就不再是外部验证。真正的外部性需要第三个队列，最好是不同平台、不同人种、前瞻收集。

### 构念的外推：从"表达相关"到"药物靶点"

CYP2C9 是药物代谢酶。本文自己也观察到它在肿瘤中下调、与较好的临床病理特征相关；把这样一个"低表达与好预后相关"的基因当作抗 HCC 治疗靶点，需要一套方向性论证（抑制它是否抑制肿瘤生长？），文中没有。G6PD 的靶点逻辑相对合理（NADPH 供给与奥沙利铂耐药），但同样没有任何实验。摘要写 "molecular docking that validated strong binding affinities, suggesting their potential as novel therapeutics"——对接只能排序假设，不能"验证"结合；从打分到"novel therapeutics"之间隔着酶活、细胞活力、类器官与原位瘤模型四道关。

### 单细胞与空间证据承载不了"高转移潜能"

结果写 "CYP2C9 and G6PD are primarily localized in malignant hepatocytes with high metastatic potential"。全文没有任何转移潜能测量：没有原位移植、没有循环肿瘤细胞、没有转移灶样本。单细胞部分只显示两个基因在恶性肝细胞中表达相对高，这在肝脏这种本就高表达 CYP2C9 与 G6PD 的器官里并不意外，正常肝细胞同样表达。空间部分只有一张切片，由"肝癌细胞与单核细胞位于肿瘤边缘、其他细胞位于中心"推出 "liver cancer is highly aggressive and metastasizes"，是从一张图的分布跳到临床行为。

### 免疫微环境的差异可能由纯度驱动

Fig 3D 显示高、低风险组的肿瘤纯度不同。免疫浸润评分、检查点表达与 TIDE 值都受纯度强烈影响，文中没有做纯度校正，也没有把纯度作为协变量。加上前述 TIDE 方向写反，这一整块"免疫特征"的结论目前不能使用。

### 与自家前期工作的关系

Introduction 说 Kinic 修饰 "first reported in 2021"，讨论又说它是 "a newly identified acylation modification discovered in our laboratory"。两句并存，读者无法判断这一修饰的首报归属。更实质的是：84 个"Kinic 相关基因"清单来自 GeneCards 与作者引用的自有文献，整个指数的生物学前提因此是自指的——若 Kinic 修饰本身在 HCC 中的位点与功能尚不清楚，用它命名一个纯转录本评分，会把一个未验证的前提传给后续所有推论。

### 缺的关键验证

独立的第三个队列；与 TNM/AFP 等基线的 C-index 与 NRI 比较；校准斜率与截距；纯度校正后的免疫分析；任一化合物的酶活或细胞实验；以及最关键的一条——在 HCC 样本中真正测一次 Kinic 修饰水平，看它是否与 KinicI 相关。没有最后这一条，指数名称与其内容之间的缺口始终存在。

DeepSeek
