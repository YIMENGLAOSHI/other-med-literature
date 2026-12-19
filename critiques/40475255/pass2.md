# 尿液代谢组学揭示猴痘患者类固醇激素合成通路的代谢紊乱（*iScience*，2025）
证据基础：全文（*iScience*，2025；DOI: 10.1016/j.isci.2025.112554，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### 「caused」出现在只有一次横断面采样的研究里

摘要写「MPXV infection caused severe disorders in the metabolic pathways of steroid hormones such as testosterone and progesterone in humans」，标题用「reveal」，讨论用「MPXV infection caused a significant downregulation of hormone levels」。但设计是单时点横断比较：每位受试者一份尿样，没有感染前基线、没有恢复期随访、也没有同一人的纵向配对。横断数据能说明的是「感染组的激素水平低于健康组」，不能说明「感染导致下降」；把差异写成 caused，读者会以为存在时间上的先后关系。作者在「Limitations of the study」中写「The conclusion that MPXV infection leads to the downregulation of steroid hormones also needs further clarification in cells or animals」，这句自认与摘要的 caused 直接冲突。

### 最可能的混杂是「急性住院」对「慢性门诊」，而它没有被处理

四组的临床处境完全不同：MPXV 患者是出现皮疹后就诊并住院的急性期患者，HIV 组则是「collected from outpatient visits of patients who had been HIV-positive for many years and were on antiretroviral therapy with controlled viral loads」的稳定门诊人群，健康对照是招募的志愿者。急性感染、发热、进食减少、卧床与住院环境会同时压低睾酮与孕酮（危重症与急性病相关的性腺轴抑制是常见现象），而稳定的门诊 HIV 人群不会出现这种抑制。于是「MPXV 组激素低、HIV 组激素高」这一对比，至少有三个不需要病毒参与的解释：急性病本身、住院期间的饮食与作息、以及采样的时间点。全文没有测量病程天数、体温、体质量指数、进食或肾功能，也没有把任何一个作为协变量。

### 同一个「标志物」在文中有三个名字，指向三种不同的分子

摘要写「5′-dihydroadenosine and uric acid can serve as potential molecular markers for MPXV and HIV-MPXV co-infected patients」；结果节写「5′-dehydroadenosine (AUC-ROC = 0.963), urocanic acid (AUC-ROC = 1), and pseudouridine (AUC-ROC = 0.8426)」；讨论节又写「5′-Dihydroadenosine ... was significantly reduced ... 5′-dihydroadenosine and uronic acid can be considered as potential biomarkers of MPXV infection and HIV-MPXV coinfection」。dihydro 与 dehydro 是两个不同的化合物（二氢与脱氢），uric acid（尿酸）、urocanic acid（咪唑丙烯酸）与 uronic acid（糖醛酸）更是三种完全不同的物质。诊断标志物是全文最可能被后续研究直接引用的部分，而它的化学身份在摘要、结果与讨论三处各不相同。Table S3 的图注写「5′-Dehydroadenosine」，与结果一致，与摘要不一致。任何一个读者都无法确定该去买哪一个标准品。

### 靶向验证自己说不显著，摘要说确认

讨论接近结尾处的原文：「Unfortunately, due to the relatively small cohort size, the targeted metabolomics validation results did not achieve statistical significance in p values」。而摘要是「Confirmed by targeted metabolomics and ELISA methods, MPXV infection caused severe disorders in the metabolic pathways of steroid hormones」。靶向定量是本文唯一带标准曲线的定量环节（43 种类固醇标准品，Table S5、S6），它没有达到显著，意味着非靶向发现的激素下降在定量层面未获支持；ELISA 只是两个化合物（睾酮与孕酮）的相对水平。把「未达显著」的验证写成「confirmed」，是本文最直接的结论越界：读者从摘要得到的印象是「两条独立方法互相印证」，而实际情况是定量验证未通过、只有两个激素的 ELISA 结果方向一致。

### 通路富集里出现「prostate cancer」，说明富集结果不能被当作机制

「KEGG pathway analysis of differential metabolites for each pairwise comparison」一节报告「steroid hormone biosynthesis, cholesterol metabolism, cortisol synthesis and secretion, prostate cancer were disrupted when MPXV infection occurred regardless of whether infected with HIV or not」，并把这三条通路列为 MPXV 组受影响最大的前三。问题在于「prostate cancer」是 KEGG 的疾病图谱，其被点亮只是因为类固醇激素合成的中间产物恰好落在该图的节点上，与前列腺癌生物学无关。同理，「cortisol synthesis and secretion」是内分泌腺的调控图谱。把这些图谱名并列成「被破坏的通路」，会把代谢物集合的重叠误读为生理系统的损伤；而真正的机制信息——哪一步酶反应受阻、底物与产物的比值如何变化——在正文中没有给出任何一个。

### 从激素下降到「抗炎能力下降」，中间没有任何免疫测量

讨论写「suggesting that MPXV may inhibit the secretion of these hormones by hijacking the hypothalamic-pituitary-gonadal axis, thereby reducing the host's anti-inflammatory ability and causing a disease response in the host」，摘要进一步写「increasing the anti-inflammatory capacity of patients may play a role to some extent against mpox」。全文没有测过任何一个炎症因子、免疫细胞亚群或皮质醇的昼夜节律；「抗炎能力」是一个未测量的构念。作者在局限性中承认「the levels of various inflammatory factors in patients after MPXV infection need further verification」，但摘要已经把「提高抗炎能力」写成了可能的应用方向。这类表述一旦进入综述，会被当作「猴痘患者存在免疫抑制、可考虑抗炎辅助治疗」的依据，而现有证据只是一个横断的激素浓度差。

### 外部效度被单一人群锁死，但结论没有标注边界

Table 1 显示 49 例全部为男性、中位年龄 32 岁、HIV 合并率 53.06%、梅毒 32.65%，正文写「86% had a history of sexually transmitted infections」。这是 2023 年 6 月至 7 月单一医院收治的男男性行为人群样本，且以住院病例为主（「Individuals sought medical attention and were hospitalized」）。猴痘在儿童、孕妇、免疫抑制者与非洲地方性流行区的表现不同，本文的代谢特征不能外推到这些人群；讨论却把结论写成「MPXV infection」的一般属性，没有一句限定在「成年男性、主要为 MSM、住院病例」。

### 无法核实（需补充材料）

各组采样时的病程天数与发热状态；住院期间的饮食与补液记录；肾功能与尿比重；HIV 组的 CD4 计数、病毒载量与抗病毒方案；激素类用药的品种、剂量与采样间隔；靶向定量的具体 P 值与效应量；炎症因子的任何实测值；独立验证队列。以上信息决定「MPXV 导致激素下降」这一因果表述能否成立，正文均未提供，本批判无法核实。

DeepSeek
