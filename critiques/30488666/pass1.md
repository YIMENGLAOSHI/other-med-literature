# FAM3B（PANDER）作为 FOXO1 共激活因子促进肝细胞糖异生（*Journal of Cellular and Molecular Medicine*，2019）
证据基础：全文（*Journal of Cellular and Molecular Medicine*，2019；DOI: 10.1111/jcmm.14073）

## 第一遍：研究方法与统计

### 统计只有 t 检验，而设计几乎全是多组

Statistical analysis 全文两句话："Data were displayed as the mean ± SEM, and statistical differences between two groups were analysed by t tests. P < 0.05 was considered statistically significant."。可是主要图都是三组或四组设计：Fig. 7F 同时有 FOXO1、FOXO1+PANDER、FOXO1+突变体 PANDER 与 GFP 对照；Fig. 8A–D 是 Ad-GFP／Ad-PANDER 与加/不加 AS1842856 的 2×2 组合；Fig. 9A–D 是 siRNA 与腺病毒的析因组合。这些图注一律写 "\*P < 0.05 vs control cells, or between two indicated groups of cells"——"或两组之间"意味着比较是事后挑选的。多组设计只用两两 t 检验，既没有方差分析，也没有交互项检验，因此"PANDER 加 FOXO1 是否大于二者单独之和"这一共激活的核心问题在统计上从未被正式提出。

### n = 3–5，且是区间而非定值

图注统一写 "N = 3‐5"（Fig. 2A、Fig. 7、Fig. 8、Fig. 9），个别写 "N = 5"（Fig. 1B）。区间式的 n 说明不同面板的重复次数不同，而哪个面板用了 3 次、哪个用了 5 次，读者无法得知。对 Western blot 的灰度定量，三次独立实验已经是最低限度；对葡萄糖生成这类生化终点，n = 3 的组间差异在 ±20% 量级时检出力很低。全文没有样本量估算，也没有说明"独立实验"是不同批次细胞还是同批细胞的复孔。

### 共定位的定量把细胞当成了样本

Fig. 1E、F 报告"约 50%–60%（小鼠原代肝细胞）与约 70%（HepG2）的 PANDER 位于核内"，图注写 "At least 50 cells were analysed"。50 个细胞来自 3 次独立实验，但统计时以什么为单位没有交代：若以细胞为 n，则同一张盖玻片上的细胞高度相关（同一批转染、同一批抗体、同一天成像），P 值会被高估；若以实验次数为 n，则 n = 3，与图注的 "at least 50" 不一致。同类问题出现在 Fig. 3A、B 的共定位与 Fig. 4、Fig. 5 的核质分布——这些图只给"代表性图像"与比值数字（如 0.27/0.73 对 0.05/0.95），没有给离散度。

### 亚细胞分离缺纯度与回收率的定量

线粒体、胞质与核组分的分离用的是商业试剂盒（Applygen C1260、P1200），流程写得细（800 g 两次、10 000 g 一次、12 000 g 洗涤三次），标记蛋白也选了 COX4 与 Lamin B1，这一点规范。缺的是交叉污染的定量：没有报告胞质标记在核组分中的残留比例，也没有报告核蛋白的回收率。Fig. 1B 的结论是"PANDER 存在于胞质与核、不存在于线粒体"，而"不存在"这一阴性判断在没有加载量与灵敏度说明时很难成立——尤其在 PANDER 有三个不同分子量形式（26 kD 全长、22 kD 分泌型）的背景下，条带归属本身就需要阳性对照。

### 腺病毒过表达的剂量没有落在生理范围

Methods 统一用 50 MOI 的 Ad-PANDER 或 Ad-LacZ、Ad-GFP，感染 20–32 小时后检测。全文没有报告感染后 PANDER 蛋白相对内源水平升高了多少倍。讨论提到"肥胖条件下核内 PANDER 增加约 2–3 倍"，而 50 MOI 的腺病毒通常带来十倍以上的过表达；若过表达幅度远超病理状态，那么由此得到的"PANDER 扣留 FOXO1"可能只是高浓度蛋白的非特异效应。要论证生理相关性，至少应给出剂量梯度（如 5、20、50 MOI）下的效应曲线，或改用生理水平的稳定表达体系。

### siRNA 只敲到一半，却承担了"必需性"论证

Fig. 9C、D 用 siRNA 敲低 FOXO1 后 PANDER 促糖异生作用减弱，这是全文最接近因果的一步。但作者自己写明 siRNA 使 FOXO1 mRNA 下降 "about 40%‐50%"、蛋白下降约 50%，讨论也承认残余 FOXO1 可能仍被 PANDER 激活。50% 的敲低不足以支撑"FOXO1 是必需中介"的结论：残余一半的 FOXO1 若被 PANDER 充分激活，表型仍会出现。更关键的是缺一个"敲低 PANDER 后 FOXO1 过表达的效应是否不变"的对称实验——文中确实做了（Fig. 9A、B），结论是"影响很小"，但同样是 40%–50% 敲低下的阴性结果，检出力不足时阴性不能当作"无作用"。

### 突变体实验混淆了"结合位点"与"蛋白折叠"

Fig. 7F 用 Cys91/Cys229 双突变的 PANDER 说明其不能增强 FOXO1 转录活性。作者在前文已注明该突变使 PANDER "cannot be processed and released ... due to the change of structure"。也就是说，这个突变体是一个整体构象改变、加工受阻的分子，它失去活性既可能因为失去与 FOXO1 的结合界面，也可能因为蛋白根本折叠异常。要定位结合区域，需要做截短体系列（N 端、C 端、分段）并逐一检测结合与功能；作者在讨论中承认 "the region in PANDER protein which directly interacts with FOXO1 still remains unknown"，那么这组突变体实验就只能作为"该二硫键对功能重要"的证据，不能作为结合界面的证据。

DeepSeek
