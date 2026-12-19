# 肠道菌群失调促进高血压的发生（*Microbiome*，2017）
证据基础：全文（*Microbiome*，2017；DOI: 10.1186/s40168-016-0222-x）

## 第一遍：研究方法与统计

### 三组比较全用两组秩和检验，协变量没有进入模型

全文的差异分析基本是 Wilcoxon 秩和检验加 Kruskal-Wallis，正文给出的 P 值为 "P = 0.024, C vs P; P = 0.04, C vs H"（基因数）与 "P = 0.023, C vs P; P = 0.016, C vs H"（Shannon 指数）。三组同时比较却拆成两两对比，既没有整体检验后的多重比较校正，也没有把性别、空腹血糖、BMI 放进模型。作者自己写 "Although the gender ratio is discrepant among groups (Additional file 1: Table S1)"，并报告空腹血糖 "P = 0.026, C vs H"。而 Prevotella 的丰度与性别、饮食、口腔卫生关系密切，这些变量不入模，组间差异无法与人群构成差异分开。Prevotella 型肠型在不同性别与饮食习惯中的分布差异在同期文献里已有报告，本文只补了一句"未发现菌属丰度与 BMI、年龄或性别存在规律性关联"（"we found no remarkable regularity of bacterial abundance based on BMI, age or gender"），用描述性观察替代了协变量调整。

### 差异菌的判定阈值放在 P < 0.1

Results 写 "It is worth mentioning that 44 genera were differentially enriched in control, pHTN, and HTN (P < 0.1, Wilcoxon rank sum test, Fig. 2a and Additional file 2: Table S5)"。以 0.1 为阈值在探索性研究中并非不可，但把它称为"差异富集"并与后续 CAG、功能模块、代谢物层层串联，就会把一批临界结果固化成结论。文中同时说 P 值"corrected for multiple testing with Benjamin & Hochberg method"，却未说明 Fig. 2a 的 0.1 是校正前还是校正后；若为校正前，44 个属中相当一部分在校正后会消失，而 Fig. 2b 展示的 15 个属正是从这 44 个里挑出来的。这种"先放宽阈值取候选、再收紧阈值讲结果"的两步走，会让最终展示的 15 个属看起来比实际更稳。若把 0.1 换成 0.05，44 个属里剩几个、Fig. 2b 的四个富集属是否还在，读者无从判断。同一节还把 pHTN 的富集菌归为 "Enterobacter, a disease-causing bacteria linked to obesity"，属名与"致病菌"的判断都缺少本队列的定量支持。

### 粪菌移植的统计单元是供体，不是小鼠

Fig. 7 的图注写 "GF mice (n = 5 for control, n = 10 for HTN) are orally inoculated with prepared fecal contents from two patients of HTN and one normotensive control"，血压结果写 "P = 0.018, SBP; P = 0.019, DBP; P = 0.014, MBP ... t test"。也就是说，五只对照小鼠全部来自同一个供体，十只高血压小鼠来自两个供体，而 t 检验把 15 只小鼠当作 15 个独立观测。同一供体的小鼠共享菌群来源、粪样批次与隔离器环境，真正的独立单元只有 3 个。以 3 个单元做组间比较，任何供体特异的因素（年龄、BMI、用药史、粪样处理批次）都会与分组完全混淆。更细的一层是：十只高血压小鼠分属两个供体，若两位供体的菌群差异较大，组内变异就会被"供体"这一层级吞掉，t 检验的组内方差估计因此偏离真实。正确做法是以供体为随机效应做嵌套模型，或直接以供体均值作三个观测。

### 代谢组数千个变量，没有多重性校正

代谢组部分写 "we identified a total of 1290 chromatographic peaks in ES+ and 2289 variables in ES− for further analyses"，差异代谢物以 "a variable influence on projection (VIP) >1.5, and P value of t test statistics <0.05 based on the peak intensities" 判定，得到 "167 analytes ... between pHTN and control, and 215 analytes altered in HTN"。在 3579 个变量上做未校正的 t 检验，α = 0.05 时期望假阳性约 179 个，与报告的两个数字同一量级。PLS-DA 与 OPLS-DA 也没有报告置换检验或交叉验证的 Q²，无法判断分离是否来自过拟合。代谢组还有一个设计层面的问题：124 人是"随机抽取"自 196 人（"Thirty healthy controls, 31 pHTNs, and 63 patients of HTN from our previous cohort were randomly enrolled"），抽样后三组比例与主队列不同，而文中没有说明抽样是否分层，也没有比较抽样人群与全队列的基线特征。还有一点需要说明：代谢组的差异物数量（167 与 215）与菌群的差异属数（44）在量级上都显得很多，这种"大量小差异"的格局本身是未校正阈值与高维数据的常见产物，作者却把它当作生物学信号丰富的证据来叙述。

### 随机森林的一千个变量是在全数据上挑出来的

方法写 "Variable importance by mean decrease in accuracy was calculated for the random forest models using the full set of features. The number of variables was 1000 at the lowest cross-validational error. Thus, the predictive model was constructed using the 1000 most important variables, which were further applied for ROC analysis"。变量重要性一旦用全部样本计算，测试集的信息就已进入特征选择，随后在同一测试集上报告的 AUC 会系统性偏高。加之测试集仅 12 或 13 人，AUC 0.91 的 95% CI 宽达 0.75–1，这个区间的下界才是有意义的量级。此外，三个模型之间的 AUC 比较（0.91 对 0.67 对 0.47）没有做统计检验，仅凭点估计的大小就得出"CAGs + metabolites 优于 CAGs + species"的排序，在样本量为 12 时这种排序很容易随划分方式改变。文中也没有报告随机种子或重复次数，读者若换一次划分，很可能得到另一套排序；对这类小样本模型，报告"多次随机划分的 AUC 范围"比报告单次点估计更有意义。

### 测序深度的两个数字彼此不自洽

Results 写 "a total of 1211 Gb 125-bp paired-end reads were generated, with an average of 6.18 ± 1.43 (s.d.) million reads per sample"。按 196 个样本、每对 250 bp 反推，1211 Gb 对应每样本约 2470 万对读长；而 6.18 百万读长乘 196 乘 250 bp 只有约 303 Gb。两个数字相差约四倍，除非其中一个指原始数据、另一个指质控后数据，而文中没有这样说明。测序深度直接影响基因"存在"的判定（"Only genes with ≥2 mapped reads were deemed to be present in a sample"），低深度样本会系统性丢失低丰度基因，进而影响 richness 与 CAG 的构建。这一处不影响结论方向，却影响读者对"深度宏基因组"这一定位的判断：6.18 M reads 在 2016 年属于中等深度，用它构建跨 196 人的非冗余基因目录，低丰度物种的检出率会明显受限，而本文的差异恰恰集中在低丰度属（如 Butyrivibrio、Oscillibacter）。

### 独立验证队列只有三对三

验证部分写 "Finally, six subjects (HTNs, n = 3; normotensive controls, n = 3) were included in our analysis"，病例入选标准是 "SBP ≥150 mmHg or DBP ≥100 mmHg"，对照是 "SBP ≤125 mmHg or DBP ≤80 mmHg"，取自一项 2 型糖尿病研究的 174 名非糖尿病对照。三对三的比较只能提示方向，无法承担"验证"二字；而且病例取的是极端高血压、对照取的是严格正常血压，组间差异被两组极值放大，与主队列的分组标准（140/90）并不一致。此外，这批样本来自糖尿病研究的对照人群，其饮食与用药背景与开滦队列不同，把它称为"independent validation"忽略了两个队列除血压之外的系统差异。三对三的结果最多算方向一致的旁证。还有一个细节：这段验证写 "there were at least 20 genera showing consistent trends with our findings"，"trends"一词在 n = 3 时近乎没有分辨力，任何方向上的微小差异都可以称为趋势。

### 无法核实（需补充材料）

性别、空腹血糖与 BMI 在校正后的差异分析结果；Fig. 2a 的 P 值是校正前还是校正后；每个供体对应的具体小鼠编号与隔离器；代谢组的置换检验与 Q²；随机森林特征选择是否在训练集内完成；1211 Gb 与 6.18 M reads 的口径；三对三验证队列的完整临床特征——正文与所据文本所列补充材料（Additional file 1–11）均未提供，本批判无法核实。

DeepSeek
