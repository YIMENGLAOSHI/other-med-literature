# LensAge：基于深度学习的晶状体生物学年龄及其与年龄相关疾病和死亡率的关联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；14:7126；DOI: 10.1038/s41467-023-42934-8）

## 第一遍：研究方法与统计

### 训练集定义的"relatively healthy"标准不透明

模型训练用的是"relatively healthy individuals who did not report any medical history of systemic diseases and had no abnormalities in physical examination at baseline"——这个定义里，"没有系统性疾病史"具体排除了哪些疾病？高血压算吗？糖尿病算吗？亚临床的心血管病（如心电图ST段异常、冠脉钙化）算吗？"physical examination abnormalities"指的是哪些系统的检查结果？眼科异常算吗？更关键的是，1990例"relatively healthy"个体的年龄跨度是20–96岁，其中80岁以上有134例（6.7%）——在这个年龄段，"无系统性疾病史"本身就可能包含了选择偏倚（能活到80岁以上且自我报告无病的人，本身是生物学上更健康的亚群）。这些定义直接影响了LensAge模型学到的"正常老化曲线"的形状，进而影响了LensAge index=LensAge−chronological age这个差值的分布——但文中没有给出"relatively healthy"的具体排除列表，也没有给出正常老化人群的预期衰老率（每年多少单位的LensAge）。

### 模型选择的报告不充分

作者训练了四个CNN（InceptionV3、ResNet50、DenseNet、InceptionResNetV2），说"InceptionV3 models displayed best overall performance"，但Supplemental Table 1的详细内容正文没有展开——哪些指标上InceptionV3最好？MAE、R²、Bland-Altman的偏差还是特定年龄组的表现？有没有可能在年轻组ResNet50更好、在老年组DenseNet更好，而作者选择了整体平均MAE最优的InceptionV3但丢失了某个亚组的精度？此外，所有模型用的超参数（学习率、batch size、epoch数、optimizer、loss函数）都没有交代，也没有报告训练/验证/测试集的分割比例和策略（是简单的8:1:1 split还是按个体分层——同一人的多张照片会不会分到不同集合里导致数据泄露？）。Table 1里diffuse-light和slit-lamp是两个独立的模型，各有各自的参考数据集，但分析数据集里两种成像模式的样本量（3433 vs 3433例）和个体重叠度未知——是同一个个体同时做了两种成像吗？

### 关联分析中LensAge index的方向性解读与年龄分层矛盾

文中用LensAge index=LensAge−chronological age来代表"相对于同龄人的衰老速度"。Table 1和Fig. 2h,i显示：在general population中，mean LensAge index是正值（diffuse-light 2.0±5.9，slit-lamp 2.9±7.1）。但Fig. 2j,l显示，≥60岁年龄组的mean LensAge index反而低于20–40岁和40–60岁组——也就是说，60岁以上的人LensAge index平均来说比年轻人更接近0甚至负值。这与"随着年龄增长个体间衰老差异应该增大"的直觉相反，作者解释为"aging diversity may reduce at older ages"，但另一种更可能的解释是：模型在≥60岁人群里的精度下降了。因为训练集里≥60岁的"relatively healthy"个体有641例（32.2%），而general population里≥60岁有2522例（73.4%），且general population里包含不健康个体。模型对老年人晶状体的识别能力可能因为训练样本中"健康老年人"的代表性不足而偏移。这个模型偏差会直接影响到后面疾病风险和死亡率关联的LensAge index的解读——如果模型在老年人中系统性低估LensAge，那老年组里LensAge index为负的人可能只是模型误差，而不是"生物学年龄更年轻"。

### 疾病风险关联模型的协变量处理

作者在logistic模型里调整了"chronological age, sex, race, region, occupation, smoking and alcohol intake status"。这里有两个问题：第一，LensAge index本身就是LensAge−chronological age，而模型里又同时放入了chronological age作为协变量——这等于在检验"在同一年龄的人中，LensAge index高的人是否疾病多"，这在数学上等同于"控制chronological age后，LensAge对疾病的预测价值"，是合理的做法，但正文没有明确说明，读者可能误以为LensAge index可以不依赖chronological age独立预测。第二，协变量里"race"只有两个值（Chinese 98.1% vs Non-Chinese 1.9%），在logistic回归里几乎没有信息增益；"region"在文本中没有定义（是广东/海南？还是其他地理区域？）；"occupation"也没有定义（体力/脑力？还是具体职业？）；smoking和alcohol intake status的编码方式（当前/曾经/从不？日剂量？）都没有说明。这些模糊的协变量声明削弱了"adjusted OR"的可信度。

### 死亡率分析的Cox模型假设

"to evaluate the predictive performance of the LensAge index for all-cause mortality using Cox proportional hazards regression models adjusted for chronological age..."——但Cox比例风险模型的比例风险假设（proportional hazards assumption）需要检验。如果LensAge index对死亡率的效应随时间变化（比如前5年效应强、10年后效应弱），那比例风险假设不成立，HR会被高估或低估。文中没有报告Schoenfeld残差检验的结果，也没有用时间依赖协变量或分段Cox来处理。此外，adjusted HR=1.08，95% CI 1.01–1.15，p=0.0243——这是每增加1年LensAge index的死亡率HR，CI的下界接近1（1.01），说明效应量相对较小。

### 无法核实（需补充材料）

"relatively healthy"的具体排除疾病列表和physical examination abnormalities的定义；四个CNN模型的超参数、训练/验证/测试集分割策略、是否存在同一人多照片跨集合的数据泄露；两个成像模式参考数据集与分析数据集的个体重叠情况；≥60岁组LensAge index mean低于年轻组的模型偏差分析；协变量中region、occupation、smoking/alcohol的具体编码方式及缺失值处理；Cox模型的比例风险假设检验结果和随访时间分布；原始LensAge预测值、所有个体的LensAge index及协变量数据——正文均未提供，本批判无法核实。

DeepSeek
