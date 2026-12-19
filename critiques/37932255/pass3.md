# LensAge：基于深度学习的晶状体生物学年龄及其与年龄相关疾病和死亡率的关联（*Nature Communications*，2023）
证据基础：全文（*Nature Communications*，2023；14:7126；DOI: 10.1038/s41467-023-42934-8）

## 第三遍：写作、报告规范与可复现性

### Nature Communications的方法学报告要求——本文达标但可复现性有限

文中声明遵循ARRIVE（动物实验）、STROBE（观察性研究）、TRIPOD（预后研究）报告规范。STROBE方面，Figure 1提供了工作流程，Table 1给出了基线特征，方法节有样本来源、纳入排除、统计方法描述——这些形式上达标。但深度学习模型的报告透明度受限于期刊篇幅和Supplemental Materials的访问性：四个CNN的架构参数、学习率、batch size、epoch、optimizer、dropout rate等全部在Supplemental Table 1和Supplemental Methods里，无法在正文中看到。对于计算机视觉领域，可复现性通常要求发布代码和模型权重——文中Data availability只说"source data are provided as a Source Data file"，但模型代码、权重、超参数搜索空间都没有公开（至少在PDF可见版本中）。

### 数字的内部一致性

Table 1里"Total participants"行写"1990"为diffuse-light和slit-lamp的参考数据集，但两个模式是不同的训练集还是同一批人？diffuse-light有4542张图像对应1990人，slit-lamp有3713张图像也对应1990人——如果是同一批人的两种成像，那1990是对的；如果是两批独立的1990人，那Table 1的写法就有误导性（"Total participants"列头在两种模式间复用了，没区分"同一批人两种模式"还是"两批人各一种模式"）。Figure 2a,c的个体级R²=0.89和0.82，但Fig. 2a的图注写n=525（diffuse-light mode）、Fig. 2c写n=430（slit-lamp mode）——为什么1990参考数据集中只有525和430人出现在R²散点图里？是因为每个人只取了多张照片的平均后有525人有diffuse-light、430人有slit-lamp？还是因为模型只在这525/430人上做了个体级预测？这个数字差异（1990 vs 525）需要解释。

### 图注的自明性不足

Fig. 2e,f的attention maps图注只说"Representative attention maps for age estimation"，没有说明attention map是来自哪个模型（InceptionV3）、用的是什么方法（Grad-CAM？SE-Net的channel attention？）、颜色范围代表什么（蓝-黄-红是低到高的attention吗？）。这在计算机视觉论文里是常见的省略，但对不熟悉深度学习的读者来说，图注里的attention map可能意味着什么并不清楚。Fig. 3a的OR/95% CI森林图注只说了diffuse-light和slit-lamp两种模式，没有说明正号代表什么（LensAge index正组vs负组的OR），也没有说明Cox模型的HR含义（每增加1年LensAge index的死亡率HR）。

### 统计方法的报告不完整

logistic回归"adjusted for chronological age, sex, race, region, occupation, smoking and alcohol intake status"——但没有说明这些协变量的编码方式（比如region是nominal还是ordinal？smoking是never/former/current三分类还是yes/no二分类？），也没有说明缺失值处理（如果region有20%的缺失值，是删除这些病例还是多重插补？）。Cox回归里"each 1-year increase in the LensAge index"——如果LensAge index的分布是mean 2.0±5.9，那"每增加1年"对应一个很小的实际变化（大约是SD的1/6），可能需要报告更临床友好的效应量（如每增加5年LensAge index的HR），否则读者很难理解HR=1.08的实际意义。"two-sided Student's t tests"用于年龄组间LensAge index的比较（Fig. 2j,l），但LensAge index的分布很可能非正态（两端有长尾），应该用Mann-Whitney U检验或报告中位数比较。

### 伦理声明与知情同意

文中说"All participants provided written informed consent and the study was approved by the Institutional Review Board of Zhongshan Ophthalmic Center of Sun Yat-sen University (approval number: 2018-020)"——这是规范的伦理声明。但文中的participants有两个来源：参考数据集（"relatively healthy individuals"）和分析数据集（"general population including both healthy and unhealthy participants"）。分析数据集来自哪里？是中山眼科中心的患者队列还是社区筛查队列？如果是患者队列，那"general population"这个词有误导性——因为患者是已经就医的人群，不是一般人群的随机抽样。Table 1的分析数据集平均年龄66.0±11.5岁（slit-lamp），比参考数据集的55.3±18.0岁老了10岁，说明分析数据集可能偏向老年患者。

### 数据可得性的实质内容

Data availability写"source data are provided as a Source Data file"，补充材料有Supplemental Tables 1–13和Supplemental Figures 1–5，以及Figshare上的Source Data file。但Source Data file里有什么？是所有个体的LensAge预测值和chronological age？还是只汇总了Figure里的数据点？模型代码、权重、超参数搜索空间是否公开？这些在PDF可见版本中无法核实。对于一篇以深度学习为核心方法的Nature Communications论文，模型不公开会严重限制可复现性。

### 无法核实（需补充材料）

四个CNN模型的完整架构、超参数、训练脚本、模型权重是否公开；参考数据集与分析数据集是否同一批人、两种成像模式的个体重叠度；Figure 2a,c的n=525/430来源解释；协变量region/occupation/smoking/alcohol的具体编码方式及缺失值处理；Cox模型随访时间框架、失访率、事件类型；Source Data file的实际内容；分析数据集的来源（患者队列还是社区队列）及是否为一般人群——正文及可见补充材料均未提供，本批判无法核实。

## 版本与同行评审状态

本文元数据中没有peer_reviewed记录。所据文本来自Nature Communications出版的PDF版本（含期刊排版页眉页脚、DOI: 10.1038/s41467-023-42934-8、Article number: 7126、接收日期2023年10月25日）。期刊Nature Communications为开放获取期刊，同行评审类型为"single-blind"，但本文的PDF正文中没有声明审稿人数量、是否经过多轮修改、是否有审稿意见与作者回复随文公布。PDF版本显示为最终出版稿，接收日期与在线发表日期（2023年11月14日）间隔较短，未见预印本或勘误记录。Nature Communications的PDF版本通常包含完整的Supplemental Materials目录链接，但可见版本中Supplemental Tables 1–13和Supplemental Figures 1–5的实际内容无法核实。

DeepSeek
