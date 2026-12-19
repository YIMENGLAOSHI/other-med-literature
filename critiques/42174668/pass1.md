# 2bRAD-M 揭示三阴性乳腺癌瘤内微生物对新辅助化疗的不同反应（*Journal of Translational Medicine*，2026）
证据基础：全文（*Journal of Translational Medicine*，2026；DOI: 10.1186/s12967-026-07851-7，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 两组独立样本用了"配对"Wilcoxon 检验

`Materials and methods` 的统计段写"Wilcoxon analysis was used to assess overall disparities"，α 多样性的比较写作"paired Wilcoxon test"，β 多样性用 PERMANOVA。pCR 组（25 例）与非 pCR 组（19 例）是两组不同的患者，不存在配对关系；用配对检验处理独立样本，会低估组间方差、放大显著性。

这不是术语笔误能解释的：同一段还把 LEfSe 的 LDA 阈值设为 2，把差异物种的筛选标准设为"P < 0.05"，两条都没有提多重比较校正。1,896 个物种、524 与 692 个属、3,207 个 COG 逐一检验而不校正，得到的差异清单里绝大部分是假阳性。

### 44 例样本上训练随机森林，再在同一批样本上报告 AUC

`Results` 写用随机森林筛选标志物，经"10 rounds of 10-fold cross-validation"与稳定性选择，从 30 个候选物种中确定 7 个，再与临床特征一起做 LASSO，最终得到 3 个预测因子（Meiothermus、Age 与另一项），Discovery 队列 AUC 报告为 90.3%。

这里有两个问题。其一，7 个物种是在全部 44 例上通过稳定性选择得到的，随后报告的 AUC 若仍在这 44 例上计算，就是训练集内的表现，不是泛化能力；文中没有说明 90.3% 是交叉验证的平均 AUC 还是全样本拟合的 AUC。其二，样本量与特征数的比例失衡：44 例、1,896 个候选特征、19 例非 pCR，随机森林在这种维度下极易过拟合，稳定性选择只能缓解而不能消除。

### 同一个模型的 AUC 在三个位置是三个数

正文写"average AUC values for non-pCR and pCR reaching 90.3% (Fig. 4)"；Figure 4 的图注写"The mean AUC between the two groups reached 95.2%"；`Discussion` 写在验证队列中"achieving an average AUC value of 84.0%"。三个数分别属于哪个队列、哪一步模型、哪种验证方式，正文没有一句把它们串起来。

更值得注意的是 Figure 4 图注与正文对特征数的描述不一致：图注写"Cross-validation error curves showed that five species markers were selected as the best set of markers"，正文写"identified seven species as the candidate marker set"。5 与 7 是同一个步骤的两个结果，二者只能有一个是对的。

### pCR 的定义从未写出

全文以"病理完全缓解（pCR）"为分组变量，但从 `Materials and methods` 到 `Results` 没有一处给出 pCR 的操作定义：是 ypT0 ypN0、ypT0/is ypN0，还是残留癌负荷（RCB）0 级？三种定义下的 pCR 率可以相差十个百分点以上。

`Results` 报告 Discovery 队列 pCR 率为 25/44（56.8%），Validation 队列为 21/43（48.8%）。三阴性乳腺癌接受蒽环加紫杉类新辅助化疗的 pCR 率通常在 30%–40%，56.8% 属于偏高的一端；若采用的是较宽的 ypT0/is ypN0 定义，这一数字可以解释，但读者无从判断。

### 纳入标准与治疗方案互相矛盾

纳入标准写"patients who had received at least 1 cycle of NACT"，`Methods` 的治疗段却写"All patients received four cycles of epirubicin plus cyclophosphamide followed by four cycles of docetaxel"。一个说"至少 1 周期"，一个说"全部完成 8 周期"，两者不能同时成立。若确有只完成 1–3 周期的患者，他们的瘤内微生物组成会受治疗影响（尽管活检在治疗前），而 pCR 判定也会因治疗不足而偏低。

同一条纳入标准还写"no signs of cancer spread were detected by imaging at the first diagnosis"，而 Table 1 报告 N2 期 9 例、N3 期 7 例，合计 16 例（36.4%）区域淋巴结分期较晚。若"no signs of cancer spread"指的是无远处转移，措辞应改为"M0"；若指无任何播散，则与 N2/N3 的纳入相矛盾。

### β 多样性的检验只给了距离矩阵的名字，没有给 R²

`Results` 写非 pCR 与 pCR 的微生物组成存在显著差异（PERMANOVA，P<0.05），并给出 PCoA 图。全文没有报告 PERMANOVA 的 R²（即组别能解释的变异比例），也没有报告置换次数与所用的距离矩阵（Bray–Curtis、UniFrac 还是 Jaccard）。

R² 是判断"差异有多大"的唯一指标：P<0.05 在 44 例、1,896 个物种的高维数据里几乎必然出现，而 R² 可能只有 3%–5%，意味着组别几乎解释不了群落差异。缺了 R²，读者只看到"显著"，看不到"有多不同"。PCoA 图上两组的散点若大面积重叠，也不会在正文中被描述。

### 临床变量只进了 LASSO，没有进基线比较

`Results` 写把微生物标志物与临床特征一起做 LASSO，最终保留 Meiothermus、年龄与第三项。但 Table 1 的基线比较只做了简单的组间检验，没有把这些临床变量放进任何多因素模型来评估它们对 pCR 的独立贡献。

更值得追问的是年龄：LASSO 把年龄选进了最终模型，说明它在数值上与 pCR 有关；而 Table 1 报告两组年龄的 P=0.139（不显著）。一个在单变量检验中不显著的变量，在惩罚回归中却成为保留变量，通常提示它与其他变量存在抑制关系或非线性关系。作者没有对此作任何解释，也没有报告最终模型的系数与 OR。

### 无法核实（需补充材料）

pCR 的操作定义与病理判读者是否知晓微生物数据；随机森林与 LASSO 的完整流程、训练/验证划分与超参数；90.3%、95.2%、84.0% 三个 AUC 各自对应的数据集与验证方式；5 个与 7 个标志物的差异来源；α 多样性是否做过抽平或深度归一化；PERMANOVA 的距离矩阵与 R²；LEfSe 与差异物种检验是否做过 FDR；连续 8 周期治疗与"至少 1 周期"的实际分布；N2/N3 患者与"无播散"标准的对应关系——正文均未提供，本批判无法核实。

DeepSeek
