# 右心室流出道形态学表型与心血管结局及早死相关（*Scientific reports*，2024）
证据基础：全文（*Scientific reports*，2024；DOI: 10.1038/s41598-024-77023-3，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 所谓"验证"把发现队列原样并了进去

正文写"In our stage-two study, additional 1,065 hearts were collected between 2021 and 2023 and combined with those in stage one for further studying pSBV and tS"，而 stage two 的分析样本是 2370 例，等于 1305（stage one）+1065。也就是说，被作者当作"验证"的 2370 例里，有 55% 正是当初筛出 pSBV 的那批人。Table 2 的两列数字也印证了这一点：单变量 OR 在 stage one 是 1.890，在 stage two 是 1.825；多变量 OR 分别是 1.217 与 1.206——两组估计几乎重合，不是独立复现，而是同一批数据加上一部分新数据后的加权平均。真正的独立验证只需要报告那 1065 例的估计，这一步没有做。摘要写"The positive association between pSBV and risk of CVDs was validated"，"validated"一词因此不成立。

### 连续变量的 OR 从未交代尺度

Table 2 与 Table 3 中 pSBV 的 OR 是 1.890（1.647–2.168）与 1.206（1.065–1.367），tS 则以"≥ 3.0 mm vs < 3.0 mm"的二分形式出现。但 pSBV、心重、腹壁皮下脂肪厚度这些连续变量，OR 究竟是"每增加 1 cm"、"每增加 1 mm"还是"每增加 1 个标准差"，表注与正文都没有写。这不只是格式问题：pSBV 的中位数是 7.7 cm，若 OR 对应每 1 cm，1.21 意味着周长从 7.7 增至 8.7 cm 风险上升 21%；若对应每 1 mm，则同样的 1 cm 变化对应 1.21^10≈6.7 倍。读者无法从文本判断这个效应有多大，也就无法与其他研究比较。

### 四个结局用了四个不同的中位数切点

pSBV 在四个分析里被分别二分：CVD 用 7.7 cm（"based on the median value (7.7 cm) in the 2370 cases"）、CAS 用 7.6 cm、CM 用 7.5 cm、SCD 用 7.8 cm。中位数随子集构成变化本身是正常的，但连做四次数据驱动的二分，等于为四个结局各提供了一次"最优切点"的机会；而这四个切点又都没有在独立样本中检验。tS 的处理同类：先写"divided by quartiles of tS (2.0 mm, 3.0 mm)"，随后固定用"tS ≥ 3.0 mm (Q3)"作暴露，这个选择是在看到年龄分布之后做出的，文中没有说明为何不用连续变量或 Q1。

### 机器学习的模型是用测试集挑出来的

结果写"In the test set, well performance (AUC > 0.75) remained in 5 models, including LR, adaptive boosting trees, extreme gradient boosting trees, support vector machine, single-hidden-layer neural network"，接着写"Considering the diagnostic performance, robustness, simplicity and interpretability, the LR model was found to be an optimal diagnostic model"。八个算法跑完之后在测试集上比较并选中逻辑回归，这一步使测试集同时承担了"选择"与"评估"两个功能，报告的测试集 AUC 0.763（0.725–0.800）因此是乐观偏倚的估计。正确做法是在验证集上定型，测试集只用一次。此外，LASSO 特征筛选究竟在哪一部分数据上执行，文中没有交代——若用到了包含测试集年份在内的全部样本，特征选择本身也发生了信息泄漏。

### 病理测量的信度完全没有交代

全文的暴露变量是尸检心脏上手工测量的六个周长与厚度（pSBV、pSPV、pMV、iSCPV、tS、tF），测量细节被放在"Supplemental Method 1"，正文只说"details in Supplemental Method 1"。于是四件事无从判断：测量了几次、由几人测、间隔多久、一致性如何。对一条周长 7.7 cm 的暴露，1–2 mm 的测量误差就足以把个体在切点两侧来回搬动；而全文没有 ICC、没有 Bland–Altman、没有重复测量。固定心脏的组织收缩同样影响周长与壁厚，文中对此一字未提。R²=0.163 的线性模型与 0.73 左右的 AUC，都建立在这个未经信度检验的测量之上。

### 纤维化比较做了十次，只报了一次显著

心肌纤维化分析包含五个取材部位（后间隔、前间隔、中间隔、RVOT 前游离壁、左室前壁）× 两个病种（CAS、CM），共十次组间比较，全部用 t 检验式的 P 值报告，没有任何多重校正。唯一显著的是"posterior septum"（CAS 6.86%±2.48% vs 4.91%±2.14%，p=0.011；CM 8.11%±3.24% vs 4.88%±3.11%，p=0.005），而这恰好是作者预设的取材重点部位。方法写"Paired samples were analyzed by paired Student’s t-tests"，样本也是"Fifteen pairs ... matched age at death, sex and heart weight"，但结果只给均值±标准差与 P 值，没有给配对差值与配对检验的统计量：如果用了配对分析，就应报告配对差值；如果按独立样本算，匹配设计的信息就浪费了。

### SCD 的时间界定比通行标准宽，基线率随之改变

方法写 SCD"was defined as an unexpected natural death from heart attack that occurred within a short time period, generally within 24 h from the onset of symptoms"。以 24 小时为窗，纳入的是一批在症状出现后一天内死亡的病例，其中相当一部分在临床上会被归为"急性心肌梗死致死"而非"猝死"。这个定义直接决定了两件事：一是 SCD 组的规模（二期 946 例，占疾病主导死亡的 54.2%），二是 SCD 与 CVD 的重叠程度——因为 CAS 与 CM 既可以是 CVD 的诊断，也可以是 SCD 的基础疾病，两者并非互斥。于是 Table 3 里"调整 CAS 与 CM 后 pSBV 仍与 SCD 相关"这句话的含义变得模糊：它可能是在说"独立于基础心脏病的直接关联"，也可能只是同一个变量在同一批人身上的重复计数。作者没有给出 SCD 组中合并 CAS、CM 的比例，读者无法判断重叠有多大。

### 无法核实（需补充材料）

Supplemental Method 1 中的测量定义与操作流程；测量的重复次数与观察者一致性；Supplemental Table 1–12 中的逐项估计（含 LASSO 系数、八个模型的完整指标、切点分析）；缺失值的插补模型；逻辑回归的系数与截距（列线图据此绘制，但正文未给）；pSBV 与 tS 的分布参数（均值、SD）。以上为复算本文全部 OR 与 AUC 所必需，正文与可见图注中均无，本批判无法核实。

DeepSeek
