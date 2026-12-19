# 肠道菌群失调促进高血压的发生（*Microbiome*，2017）
证据基础：全文（*Microbiome*，2017；DOI: 10.1186/s40168-016-0222-x）

## 第二遍：证据强度与结论边界

### 因果结论建立在一个供体对五个供体的小鼠上

标题与结论写 "Gut microbiota dysbiosis contributes to the development of hypertension"，讨论更进一步称 "Our work provides the first direct evidence that highlights the pivotal role of dysbiotic gut microbiome as an important pathogenic factor for the high BP of the host"。支撑这一因果表述的是 Fig. 7：两个高血压供体植入十只无菌小鼠，一个正常供体植入五只，十周后尾套测压，SBP 的 P 值为 0.018。无菌小鼠只接受了一组供体的菌群，没有盐水灌胃的空白组，也没有交叉设计（把高血压菌群植入后再用抗生素清除观察血压回落）。这样的设计能说明"某供体的菌群与某血压水平相关"，不能说明"菌群失调导致血压升高"。作者在讨论里其实给了一个理由——"As such results were not obtained by fecal microbiota transplantation in conventionally raised mice"，即普通饲养小鼠中未观察到同样结果，因此推测免疫炎症系统参与——但这一推测没有实验支撑，反而暗示效应的可重复性依赖无菌状态这一特殊背景。

### 横断面人群数据无法确定方向

196 人来自开滦队列的一次体检，血压与粪样在同一时点采集。菌群差异既可能是高血压的原因，也可能是高血压的结果（交感激活、肠灌注改变、饮食结构），还可能是两者的共同结果（如胰岛素抵抗）。作者在背景里明确写下 "decisive evidence is still needed to determine whether gut dysbiosis is a consequence or an important causal factor"，说明自己清楚这一问题，但摘要与结论的措辞并未保留这层不确定。队列本身的纵向随访数据若存在，本可以用来检验"基线菌群是否预测后续血压"，文中没有用。本文在"高血压组全部为新诊断、未治疗"这一点上做得比多数研究干净，排除了药物这一最强混杂，但它同时意味着组间差异可能部分来自"新发高血压者的近期饮食与代谢状态"，而非长期菌群特征。

### 效应量缺席，一个不显著的 P 被写成"升高"

结果只给 P 值，不给血压差的绝对值与置信区间。Fig. 7f 的图注写 "Data are presented as mean ± s.e.m. P = 0.018, SBP; P = 0.019, DBP; P = 0.014, MBP; P = 0.11, HR; t test"，而正文写 "the HTN mice exhibited significantly higher SBP, DBP, and mean blood pressure (MBP) as compared to controls (P < 0.05), as well as elevated heart rate (P = 0.11)"。把 P = 0.11 的描述写成 "elevated"，等于把未达显著的方向性差异当作结论使用；读者若只看正文，会以为心率也升高了。缺效应量还有一层后果：无菌小鼠的基线血压本身偏低（作者引用文献说明无菌大鼠收缩压较低），若两组都处在低值区间，几毫米汞柱的相对差异在百分比上会被放大，而读者无法从 P 值判断这一差异是否具有生理意义。这也是本文引用时最容易被误用的地方：后续文献常写"粪菌移植使小鼠血压升高"，却不带"两个供体对五个供体、10 周单点尾套"这些限定。

### "前高血压与高血压几乎无差别"被同时当作两种证据

分类器部分写 "we observed poor performance on the test set when discriminating between pHTN and HTN by lower specificity and sensitivity (AUC, 0.57; 95% CI, 0.21–0.93)"，随后把这一个阴性结果解释为 "This further validated the similarity of pHTN and HTN in our previous findings"，并据此主张"前高血压阶段菌群失调已经发生、应早期干预"。同一个不显著的结果，既被用来证明"两组相似"，又被用来证明"早期已存在病理"，两种解释方向相反却共用一份数据。严格说，AUC 0.57 的置信区间覆盖 0.5 到 0.93，既不能证明有差别，也不能证明无差别。这一处理方式在逻辑上叫"以缺乏证据代替证据缺乏"：AUC 0.57 的含义是"这套特征无法区分两组"，它与"两组在菌群上确实相同"是两件事，后者需要等效性检验与预设的等效边界。作者把前者写成后者，再用后者推出临床建议，这是全文推论跨度最大的一处。

### 诊断分类器的 AUC 不能推到筛查场景

AUC 0.91（95% CI 0.75–1）与 0.89（0.65–1）来自病例对照抽样：99 例高血压、56 例前高血压、41 例对照，病例组比例远高于自然人群。在这种设计下，分类器学到的是"病人与健康人之间的差异"，而筛查场景面对的是低患病率人群，阳性预测值会大幅下降。文中没有报告敏感度、特异度、阳性/阴性预测值，也没有做决策曲线分析。以"great potential ability for detection"描述一个未在独立人群验证过的模型，超出了数据能支持的范围。分类器的另一个隐患是过拟合的方向：变量数（1000）远多于样本数（196），随机森林在这种条件下可以完美拟合训练集，测试集 AUC 仍可能偏高，因为特征筛选已经用到了全部样本的标签信息。

### 机制层（LPS—炎症—血压）全部来自功能注释

讨论写 "the enrichment of the modules for LPS biosynthesis and export in patients hints at a potential role of GM in causing low-grade inflammation"，并进一步推出 "overproduction of LPS by gut bacteria seems to be directly linked to HTN development"。这些判断的依据是 KEGG 模块的丰度差异，属于对基因潜在功能的预测，作者自己也写 "Although the functional annotation analyses are predictive"。全文没有测血清 LPS、内毒素结合蛋白、炎症因子，也没有做相关分析把模块丰度与血压或炎症指标连起来。因此"LPS 过多—低度炎症—高血压"是一条假设链，不是观察结果。若要把它变成观察，最低限度是在同一批血清中测 LPS 或 LBP、IL-6、TNF-α，并与血压和模块丰度做偏相关（控制 BMI 与空腹血糖）。本文的代谢组数据其实具备这一条件，却没有做炎症指标与菌群模块的联合分析。

### 值得肯定：数据公开与排除标准都做得比同类研究扎实

本文把原始数据存入了 EMBL ENA（"BioProject accession code PRJEB13870"），使宏基因组部分可被第三方重新分析，这在 2017 年的菌群研究中并不普遍。排除标准也写得细：癌症、心衰、肾衰、吸烟、卒中、外周动脉疾病与慢性炎症性疾病均排除；抗生素或益生菌使用在 8 周内者排除；高血压组全部为未治疗的新诊断患者，避免了降压药对菌群的干扰。这些措施显著降低了常见混杂，是本文最值得肯定的部分。此外，Fig. 1 把三组的稀疏曲线、基因数、Shannon 指数、肠型分布放在同一张图里，读者可以一眼看出"前高血压已接近高血压、两者都远离对照"这一核心格局，这种把主结果集中呈现的做法也值得肯定。

### 无法核实（需补充材料）

血压差值的绝对值与置信区间；盐水灌胃的无菌小鼠对照；菌群定植稳定性（7 天到 10 周之间）；供体的年龄、BMI、饮食与用药；血清 LPS 与炎症因子；基线菌群对随访血压的预测；分类器的敏感度、特异度与预测值；随机森林特征选择的实现细节——正文与所据文本所列补充材料均未提供，本批判无法核实。

DeepSeek
