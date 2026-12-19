# LensAge：基于深度学习的晶状体生物学年龄及其与年龄相关疾病和死亡率的关联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；14:7126；DOI: 10.1038/s41467-023-42934-8）

## 第二遍：证据强度、偏倚与结论边界

### LensAge与chronological age的高相关性是循环论证

作者报告InceptionV3模型在"relatively healthy"人群上的R²=0.89（diffuse-light）和0.82（slit-lamp），MAE=4.25和4.82年——这意味着模型在训练集里学到的"年龄预测"就是很好地拟合了chronological age。这不是意外发现，因为chronological age本身就是标签，模型的优化目标就是最小化"预测年龄-真实年龄"的MAE。如果模型能做到R²=0.89，说明它抓住了晶状体形态随年龄变化的规律——这是合理的，白内障和晶状体混浊确实与年龄高度相关。但这个R²值不能被解读为"LensAge是一个有效的生物学年龄"，因为生物学年龄的定义恰恰是"即使调整了chronological age，生物学年龄仍然能预测健康/死亡率"。如果LensAge≈chronological age + 随机误差，那LensAge index=LensAge−chronological age≈随机误差，在general population上的疾病关联就会很弱——正文里adjusted OR都是1.03–1.14量级（疾病发生）和HR=1.08（死亡率），效应量相对较小，正好符合"LensAge index大部分是随机误差，只有小部分是真实生物学差异"的预期。

### "self-monitoring"的结论超出证据

摘要里多次提到"suggesting suitability for routine self-examination of aging status"、"can conveniently work based on smartphone photographs"、"for self-monitoring the risks of age-related diseases and mortality"。但Table 1里smartphone images的参考数据集只有50例（diffuse-light mode没有smartphone数据，slit-lamp mode的smartphone参考集是50例），分析数据集里smartphone有102例——总共只有152例智能手机照片，远少于传统裂隙灯的6866例。文中没有报告smartphone模型的MAE或R²（只在Supplemental Table 1里提到传统裂隙灯四个CNN的表现），也没有报告智能手机照片的图像质量（光照、对焦、角度）对预测精度的影响。"self-monitoring"这个应用场景需要的不只是"模型能跑"，还需要：①在各种智能手机型号上精度稳定；②在非临床环境下（低光照、手抖、戴眼镜）精度可接受；③用户能独立、可靠地采集合格照片。这些都没有证据。

### 疾病与死亡率关联的方向性——是LensAge index导致疾病，还是疾病导致LensAge index？

作者用调整了chronological age、sex、吸烟等的logistic/Cox模型来检验LensAge index与疾病/死亡率的关联。但这些是横断面或回顾性数据——LensAge index是在某个时间点测量的，而疾病和死亡率是在这个时间点之后还是之前？如果LensAge index是"在诊断了糖尿病之后才变得更高"的，那模型就存在反向因果（reverse causation）。文中没有说明随访时间框架（mortality follow-up的起始点和中位随访年数），也没有区分"已患疾病"和"新诊断疾病"。更关键的是，许多与年龄相关的疾病本身就会影响晶状体——糖尿病会导致糖尿病性白内障、高血压会导致晶状体混浊、吸烟也会加速晶状体老化。所以"LensAge index高与糖尿病/高血压相关"可能只是因为这些疾病加速了晶状体变化，而不是LensAge index高提示将来会得糖尿病/高血压。

### 比较模型（LensAge vs chronological age）的优势被夸大为p<0.001

作者在Fig. 3c,d用Delong检验比较了LensAge index和chronological age的AUC差异，报告"LensAge index AUC显著高于chronological age"（p<0.0001）。但两个模型的AUC之差只有0.098（diffuse-light，0.621 vs 0.523）和0.090（slit-lamp，0.600 vs 0.510）。AUC从0.523升到0.621，在临床实践中意味着什么？如果chronological age已经在predict age-related diseases，那LensAge index带来的增量只有约0.1的AUC——这是否值得引入一个新的影像学检测？作者没有讨论AUC的临床意义（比如阳性似然比、阴性似然比、在不同prevalence下的PPV/NPV变化）。更重要的是，AUC=0.523意味着chronological age本身几乎是随机猜测——这很奇怪，因为年龄和年龄相关疾病的关联众所周知。如果chronological age的AUC真的只有0.523，那作者的数据质量或疾病定义可能有问题；如果chronological age的AUC实际上更高（比如0.7），那LensAge的增量就更小了。

### 结论段落的形容词需要限制

摘要最后一句"Overall, our study demonstrates that the LensAge index may serve as an ideal quantitative indicator for clinically assessing and self-monitoring biological age in humans"——这里的"ideal quantitative indicator"、"clinically assessing"、"self-monitoring"三个断言都超出了正文的证据范围。"ideal"需要与现有生物学年龄指标（如DNA甲基化时钟、端粒长度、炎症时钟）做头对头比较，但文中只比较了chronological age，没有比较任何已建立的生物学年龄指标。"clinically assessing"需要前瞻性验证LensAge index的变化是否能反映干预（如运动、戒烟、减重）后的生物学年龄变化，也没有。"self-monitoring"需要智能手机在实际使用场景下的精度验证，如前所述也没有。这些措辞把一个"证明了晶状体与年龄相关的深度学习模型"的技术报告，放大成了"改变临床实践的生物学年龄指标"——差距太大。

### 无法核实（需补充材料）

smartphone模型的MAE、R²、Bland-Altman分析及样本量；mortality follow-up的时间框架、失访率、事件类型（全因vs特定原因）；已患病vs新诊断疾病的区分分析；chronological age单独的AUC（Fig. 3c,d中的0.523/0.510是否可信）；与DNA甲基化时钟或其他生物学年龄指标的头对头比较；LensAge index与干预（运动、戒烟、药物）后变化的前瞻性数据——正文均未提供，本批判无法核实。

DeepSeek
