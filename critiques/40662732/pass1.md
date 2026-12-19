# 干扰素诱导的 circHOMER1 抑制抗病毒天然免疫（*mBio*，2025）
证据基础：全文（*mBio*，2025；DOI: 10.1128/mbio.01497-25）

## 第一遍：研究方法与统计

### 一套 t 检验覆盖了全部图

Statistical analyses 一节只有两句要害："Data were analyzed by Student's t-test for comparison of two samples"，"P < 0.05" 即显著。全文没有方差分析、没有多重比较校正。可是图里的比较并不都是"两样本"：Fig. 4B–E 是 IFN-β 与 ISRE 两个报告基因 × 过表达与空载；Fig. 5 有 siRNA 与两条 shRNA 两个层次；Fig. 6 有 miR-145-3p mimics、inhibitor、OTUD7B 过表达与敲低、NH₄Cl 处理、IRF3 KO 等多个臂。把这些臂拆成一次次两两 t 检验，既没有控制族错误率，也无法检验"circHOMER1 的效应是否依赖 IRF3"这一交互命题。

### 芯片筛选没有交代重复数

Results 开头写用 Arraystar Human CircRNA Array V2（8 × 15K，10,926 条探针）在 SeV 感染的 HEK293 中筛出 82 条上调、20 条下调，阈值是 P < 0.05 且倍数变化 > 2。这里没有说芯片做了几个生物学重复、P 值是哪种检验、是否做过 FDR 校正。以 P < 0.05 且倍数 2 作双重门槛，在一万条探针上得到的 102 条差异 circRNA，其假阳性数量在未校正条件下无法估计。后续 qRT-PCR 只验证了五条候选里的表达方向（Fig. 1C），没有报告验证的一致率。

### 病毒复制的读数停留在荧光与 RNA 水平

判定"circHOMER1 促进病毒复制"用的是 VSV-GFP 的荧光强度与 VSV RNA 的 qRT-PCR（Fig. 4H、5L、6E 等）。全文没有空斑试验、没有 TCID₅₀ 测感染性颗粒、没有一步生长曲线。TCID₅₀ 只在 Methods 的病毒扩增一节出现，用于标定接种量。荧光强度受细胞数、转染效率与 GFP 表达水平共同影响，qPCR 测的是 RNA 拷贝而非感染性颗粒，二者都不能替代滴度；当作者写 "promoted viral replication" 时，严格说只证明了病毒 RNA 累积增加。

### 体内实验每组 5 只，无随机化与盲法描述

Fig. 8 的体内部分用尾静脉高压注射 circHomer1 过表达质粒，随后以 2 × 10⁷ pfu/g 的 VSV 感染，读数是肺组织 HE 炎症评分、五个器官的 Ifnb1 与 VSV RNA，图注注明 "n = 5 mice per group"。缺的是：分组是否随机、炎症评分由几人盲法判读、滴鼻还是其他途径接种、动物是否出现体重下降或死亡（全文没有生存曲线与体重数据）、以及高压注射本身对肝脏与免疫状态的扰动如何对照。高压注射会在 24–48 h 内造成明显的肝损伤与急性期反应，与 Ifnb1 的读数直接冲突，这一点未见讨论。

### 荧光素酶报告没有做结合位点突变

Fig. 6C、6D 用截短的 circHOMER1 报告基因定位 miR-145-3p 的结合区（292–313 nt 与/或 363–388 nt），并用 mimics 证明抑制活性。但全文检索不到 "mutant"——没有把预测的种子配对碱基突变后复查荧光素酶活性。缺少这一步，"circHOMER1 吸附 miR-145-3p"就仍停留在"预测位点 + mimics 抑制"的水平；而 mimics 的浓度远高于细胞内该 miRNA 的生理丰度，抑制可以被任何含相似序列的载体部分复现。

### G3BP1–RIG-I 这条线几乎没有定量

摘要与 Discussion 都写 circHOMER1 "disrupts the interaction between G3BP1 and RIG-I, impairing the detection of viral RNAs by RIG-I"。支撑它的是 Fig. 7 的共免疫沉淀与共定位，没有任何结合常数、竞争实验或 G3BP1 敲低/回补的功能上位实验；也没有区分"circHOMER1 直接结合 G3BP1"与"circHOMER1 改变了 G3BP1 的亚细胞分布"。这条机制与 ceRNA 机制并列写进摘要，但没有做两者贡献大小的拆分（例如同时敲低 miR-145-3p 与过表达 OTUD7B 后剩余多少效应）。

### 体外实验基本没有样本量

除 Fig. 8 的 "n = 5 mice per group" 外，全文图注不再出现 n。qRT-PCR、Western blot、荧光素酶、RIP 各做了几次生物学重复，读者无从判断。图注只说 "Data are displayed as the mean ± SD"，而 SD 的分母正是缺失的那个数。

DeepSeek
