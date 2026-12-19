# 机器学习精确预测相分离关键残基（*Nature Communications*，2024）
证据基础：全文（*Nature Communications*，2024；DOI: 10.1038/s41467-024-46901-9）

## 第三遍：写作、报告规范与可复现性

### 摘要把 79.5% 的条件方向说反了

摘要写"PSPHunter identiﬁes nearly 80% of disease-associated phase-separating proteins"，读起来是"在所有疾病相关的相分离蛋白中，工具识别出近 80%"。而 Fig. 5c 的读数是"Overlap with disease proteins (%)"，高分组 79.5%、随机组 50.9%，其含义是"在 898 个被判为相分离的蛋白中，79.5% 与疾病相关"。两个命题的条件与结论正好互换：前者是关于工具的灵敏度，后者是关于相分离蛋白集合的疾病富集度。正文写的是"these proteins constitute nearly 80% of the PSProteome"，与图一致；摘要的这一句与正文不一致，而它恰好是最容易被引用的一句。

### 统计检验的名称在同一篇里有三种说法

Fig. 4、Fig. 6 的图注都写"All statistical tests were one-sided Wilcoxon tests"；Fig. 5c 的图注写"one-sided Student's t-test"；正文又在多处只写"significantly higher"而不指名检验。混用本身不是问题，问题在于"All"这个词——它把 Fig. 5c 的 t 检验排除在外，读者会误以为全文只用了一种检验。同一篇里还有一个相关的不一致：Fig. 3i 的图注写"n = 3"却又给出 ****P<0.0001，这两者在秩检验下不可能同时成立，说明图注的 n 与检验的统计单元不是同一个东西。

### 代码地址的域名与数据地址不一致

Data availability 给的仓库是"https://github.com/jsun9003/PSPHunter"，Code availability 写的却是"https://gitsshub.com/jsun9003/PSPHunter"，多了一个 s。同一段还给了 Zenodo 的 DOI（10.5281/zenodo.10791112），这一条是可以长期解析的，因此即便域名笔误，读者仍能通过 DOI 找到代码。但对一篇以"提供可用工具"为核心贡献的论文，代码入口的一处拼写错误会直接损耗可信度；这类链接在发表前应当逐字符核验。

### 统计单元在正文里是残基，在图注里是蛋白

Fig. 5j 的图注写"KeyRegion = 4737; NotKeyRegion = 28,992"，Fig. 5k 写"GlyPro = 1207; NotGlyPro = 3530"，Fig. 5d 写"PSProteome = 871; NonPS = 801"。把这些数字与 898 个相分离蛋白、20,000 余个人类蛋白对照可以看出，4737 与 28,992 是残基或突变层面的计数，而 871 与 801 是蛋白层面的计数。两类计数混在同一张图的图注里，且都以"n"的形式出现，读者无法判断每条比较的独立单元是什么，也无法判断 P 值是否被残基间的相关性夸大。残基层面的比较应当用蛋白作为随机效应或聚类稳健标准误。

### 细胞身份的披露只到"赠予"

"Cell lines and culture conditions"写"The MCF7 cell line was a gift from Dr. Hai Hu (Sun Yat-sen Memorial Hospital). The HEK293T cell line was kindly gifted by Dr. Jianlong Wang"，随后是培养基与血清货号，没有 STR 图谱、没有支原体检测、没有使用代次。对一篇以 GATA3 在 MCF7 中的表型作为唯一功能验证的研究，细胞身份与污染状态是结论成立的前提。相对地，抗体的披露是完整的：GATA3（ABclonal A19636，批号 4000000115，1:1000）与 β-tubulin（AC008，批号 3523022349，1:200）都给了货号、批号与稀释度，这一点值得肯定。

### 在线服务只给了技术栈，没有可用性与维护承诺

"http://psphunter.stemcellding.org/"用了 PHP、Perl-CGI、JpGraph 与 Jmoe，正文没有给服务上线日期、版本号、并发限制或数据保存策略，也没有说明若服务下线，离线版是否功能等价（Methods 提到"Users have the flexibility to adjust this parameter in our standalone version"，但未给单机版的位置与用法）。对一个声称"emerges as a crucial tool"的资源型论文，服务的长期可用性与离线等价性是读者最关心的两项，二者都没有交代。

### 数据、材料与伦理披露

公开度是本文的强项：预训练模型、训练与测试数据集、全人类蛋白组的预测概率都放在 GitHub，代码有 Zenodo DOI，未裁剪的印迹与凝胶、每张图的源数据随文提供，另有 Nature Portfolio Reporting Summary。弱点有三处：一是没有报告 100 次重采样的随机种子与"平均性能"的汇总方式，第三方无法复现同一个数字；二是软件环境只写到 scikit-learn v1.2.0，其余依赖（Gensim、PSI-BLAST v2.2.31+、MEME 5.4.1）版本零散，未给容器镜像；三是细胞系无 STR 与支原体记录，而这恰是唯一功能验证的载体。

### 无法核实（需补充材料）

100 次重采样的随机种子；"average performance"的汇总方式；Supplementary Data File 2/3/4 中关键区域与突变打分的逐条记录；MCF7 与 HEK293T 的 STR 与支原体检测；单机版程序的位置与参数说明；服务器上线日期与可用性记录；GATA3 Mut-Key 与野生型的表达量与半衰期；所据文本中"six types of ma…chine learning algorithms"一句被拆断并混入无关词，原文是否完整无法判断——以上均无法核实。

## 版本与同行评审状态

所据文本为出版方 PDF 形态的全文，文首记录"Received 2 January 2024 | Accepted 13 March 2024"，页边另有"Check for updates"标记，说明该文在出版后可能存在更新版本，但文本未说明更新内容与时间。本库元数据不含 peer_reviewed 字段，也未记录该刊对本文采用的评审类型、审稿报告是否公开，以及是否存在预印本。因此写作与报告层面的判断只能按"已发表版本"对待，无法与评审中或更新前的版本比对。

DeepSeek
