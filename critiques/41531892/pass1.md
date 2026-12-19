# KIF13B 通过稳定 PLIN5 减轻脓毒症诱导的心肌功能障碍（Research，年份未标注）
证据基础：全文（Research，年份未标注；DOI: 10.34133/research.1033）

## 第一遍：模型、归因与统计

### 全身敲除，结论却落在心肌细胞
Methods 写"Global Kif13b knockout (Kif13b−/−) mice were preserved in our laboratory"——全身敲除。作者自己在引言与参考文献里列了两篇巨噬细胞 KIF13B 的工作（促胞葬、经 USP9X 稳 TFEB 抗主动脉瘤），说明这个基因在免疫细胞与血管壁里有独立功能。脓毒症是全身性疾病，巨噬细胞吞噬、内皮通透性、肝代谢都会影响心功能与生存。用全身 KO 得出"心肌细胞 KIF13B 缺失加重 SICD"，等于把一个多系统表型归给一个细胞类型。体外用 NRCM 敲低补了一部分，但体内缺心肌特异敲除（如 αMHC-Cre 或 AAV9-shKif13b），归因链在体内这一端是断的。

### 生存实验缺终点管理与随机化
Fig 2E 的生存曲线 n=10/group，log-rank，Methods 写"Continuous survival monitoring was conducted until the death of all mice"。没有预先设定的安乐死终点（何种状态判为濒死、由谁判、盲否），也没有随机分组与笼位分配说明。对 LPS 20 mg/kg 这种高致死剂量，缺少 humane endpoint 会同时带来伦理与偏倚两个问题：哪只鼠先被取走、哪只鼠被继续观察，都会改变曲线。

### 多终点同时比较，没有校正
Fig 2G 一次报了 EF、FS、LVESV、LVEDV、LVIDs、LVIDd 六个超声指标，Fig 7E 再来一次；每个都用双因素方差分析，事后比较方法与校正都没写。六个相关的收缩/舒张指标共享同一批图像，把它们当作六个独立检验，族错误率会明显上升。Fig 3G、3I、5I、5O 的呼吸参数同样是一组四个指标打包报。

### 原代细胞的 n 是孔还是制备批
Fig 3G 与 Fig 5I 的 OCR 标 n=8/group，Fig 3C、3H 的 BODIPY 与 ROS 标 n=6/group。NRCM 来自 3 日龄 SD 大鼠，需多只乳鼠消化后混池；真正的独立单位是"一次制备—一次转染—一次铺板"，而不是 Seahorse 板上的 8 个孔。文中没有写每次制备用几只乳鼠、共几次制备。以孔为 n 时，处理效应的标准误会被系统性低估。

### 互作证据停在过表达层面
Fig 6B 的 co-IP 是 NRCM 转染 hKIF13B-GFP 与 hPLIN5-HA 之后做的，不是内源蛋白；Fig 6A 的 HDOCK 结构预测只是计算，不构成结合证据。缺的是内源 co-IP（用抗 KIF13B 拉 PLIN5）、以及定位结合界面的截短体或点突变（破坏结合但不改变蛋白稳定性），后者才能把"结合"与"稳定"两个功能分开。Fig 6D 的 CHX 加 CQ/MG132 实验只给了代表性印迹，没有半衰期拟合与定量，图注也没写重复次数。

### 基因治疗的对照不完整
Fig 7 在 Kif13b−/− 背景上回补 PLIN5，n=6，改善了 EF/FS 与纤维化。缺两组：AAV9-PLIN5 打到 WT 脓毒症鼠（看是否还有额外获益，判断效应是否只发生在缺失背景）、AAV9-空载体在 WT（病毒与手术的对照）。文中也没报心脏转导效率，以及回补后 PLIN5 是否回到 WT 水平（Fig 7B 只有 n=3 的代表性印迹）。若回补后 PLIN5 远高于生理水平，"纠正缺陷"与"药理过表达"两种解释无法区分。

### 人类数据不在方法里
讨论写"we observed a marked elevation in the methylation level of KIF13B in peripheral blood samples from septic patients compared with those of healthy controls (data not shown)"。这句话既无例数、无检测方法、无伦理审批，也不在 Methods 的任何一节。它出现在讨论中段，承担着"KIF13B 下调可能源于高甲基化"这一机制假设的全部人源支撑。

### 剂量与时程的临床距离
20 mg/kg 腹腔 LPS 是内毒素休克模型，6 小时取心超属于极早期；CLP 作为"一致性验证"放在补充图 S3。临床上 SICD 多在感染后 24–72 小时以可逆的收缩功能下降出现。模型与临床时相之间的差异，文中没有讨论。

DeepSeek
