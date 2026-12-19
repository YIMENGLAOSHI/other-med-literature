# 肠道菌群特征用于血吸虫病无创检测的潜力（*Frontiers in Immunology*，2022）
证据基础：全文（*Frontiers in Immunology*，2022；DOI: 10.3389/fimmu.2022.941530，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 横断面关联被写成了"检测工具"

标题是"Potential Gut Microbiota Features for Non-Invasive Detection of Schistosomiasis"，摘要是"have a robust predictive accuracy (AUC: from 0.8182 to 0.9639) for detecting liver injuries"，结论段是"could be considered as potential biomarkers for detecting liver injuries"。但从设计上看，这是一次横断面抽样：小鼠在 49 或 56 dpi 一次性取材，人在一次门诊中采一次粪。全文没有纵向随访、没有治疗前后配对、没有"基线菌群能否预测后来发生纤维化"的时间关系。横断面数据能支持的是"患病者的菌群与对照不同"，不能支持"该特征可用于检测"。诊断工具的成立还需要一个与目标人群一致的外部验证队列、一个预先固定的阈值、以及在该阈值下的敏感度与特异度；本文三者皆无。

### 人类那一组只有 11 例病例，诊断与分期信息几乎全缺

`Subjects and Sample Collection From Humans` 一节写"Twenty-six participants (with S. japonicum infection or without) of the previous study were more than 30 years old, and they were initially screened for Schistosoma spp. eggs in feces using the Kato-Katz method, and finally, twenty-six stool samples (15 controls, 11 patients) were colllected"。三件事没有交代：Kato-Katz 做了几片、几次（单次单片的敏感度在低强度感染下可以很低）；11 例病例的感染强度（EPG）、是否已接受吡喹酮治疗、治疗距采样多久；以及最重要的，这 11 例的肝纤维化分期是什么。全文的主张是"检测肝损伤"，但在人身上既没有肝活检、也没有弹性成像或超声分级与这 11 例逐一对应——`Liver Stiffness Measurement in Humans` 那一节的 12 例是另外招募的 HBV 肝硬化患者，不是血吸虫病例。也就是说，人身上的"金标准"从头到尾不存在，AUC 0.8385 是在"有虫卵 vs 无虫卵"这个二分类上算出来的，而不是在"有肝损伤 vs 无肝损伤"上算出来的。

### HBV 组作为"特异性"的证据不成立

`Gut Microbiota Features Reflected ...` 一节的收尾写"However, none of these gut microbiota features was associated with liver injuries induced by the non-parasitic factor (hepatitis B virus, HBV) in humans"，讨论据此写"which may highlight the specificity of predicted models"。这个推论有三处问题。第一，HBV 组是 12 例已确诊的肝硬化患者，与血吸虫组的 11 例在年龄结构、性别、病程、用药上都没有匹配，两组之间任何差异都可以来自这些变量而不是病因。第二，阴性结果本身不能证明特异性：12 例的样本量下，一个中等效应根本不可能达到显著，作者把一个功效不足的阴性结果当成了"没有关联"的证据。第三，作者自己引用的文献与这一结论相反——讨论写"Blautia, a genus of Firmicutes with potential probiotic properties ... is lessened in chronic liver diseases and hepatocellular carcinoma patients"，而本文的结果是 Blautia 与纤维化正相关（Fig 3）。同一种菌在"慢性肝病里减少"与"本文纤维化里增多"之间，作者没有做任何调和。

### 用益生菌组当"非致病因素"对照，比较失去了意义

`Distinct Signatures of Gut Microbiomes at the Different Time Points ...` 一节写"we compared the difference in the gut microbiota of mice infected with non-pathogenic factors and pathogenic S. japonicum"，随后的"non-pathogenic factor"是"mice treated with Bacillus subtilis"。枯草芽孢杆菌是一种益生菌处理，不是肝损伤模型，也不产生纤维化；把它与血吸虫感染并列成"非致病因素 vs 致病因素"，两者在肝损伤这一终点上根本不可比。得到的"Bacteroides and Blautia ... could be considered as potential predictors for distinguishing S. japonicum-infected and Bacillus subtilis-infected mice"（Fig S4D）因此没有临床含义：能区分"感染了血吸虫"与"吃了益生菌"，不等于能区分"有肝损伤"与"无肝损伤"。真正需要的对照是另一种可致肝纤维化的因素（如 CCl4 或胆管结扎），而这类对照只出现在讨论的文献回顾里。

### 属水平的相对丰度变化可能只是总负荷变化

16S 扩增子给的是相对丰度，"Bacteroides 升高"可以有两种来源：该属绝对数量增加，或别的菌减少导致其占比上升。本文没有做总菌量定量（qPCR 16S 拷贝数），也没有做绝对定量测序，因此无法区分这两种情况。这一点在血吸虫感染里尤其要紧：感染可致肠道炎症与蠕动改变，粪便含水量与总菌量都可能大幅变化，而相对丰度的分母随之漂移。Fig 2C 用 STAMP 报的是属水平的比例差异，Fig 3 的相关也是比例，全文没有一个绝对量的锚点。

### "首次"与因果措辞

讨论写"first showed a significant correlation with the level of hepatic granulomas, fibrosis, hydroxyproline, ALT or AST in S. japonicum infection-induced disease"，这是一个优先权声明，正文没有给出检索依据；而作者自己在同一段承认"There are still ... previous studies"已报告过血吸虫感染与菌群的关系。因果方面，讨论有一处处理得比较克制："the causal association between gut flora and schistosomiasis is unclear, and it deserves further studies"，这句话是对的；但摘要与结论的"predictive""detecting"在语气上已经越过了这条自陈的界线。

### 无法核实（需补充材料）

11 例血吸虫病例的 EPG、治疗史与肝纤维化分期；Kato-Katz 的片数与次数；两组人群的年龄、性别、BMI、饮食与抗生素使用；HBV 组与血吸虫组的匹配方案；粪便总菌量的绝对定量；菌群特征在治疗后的纵向变化；外部验证队列。以上任一项缺失都会改变"能否作为检测工具"的答案。

DeepSeek
