# 结肠炎中升高的 NO 经抑制 AhR-Cyp4f13-NF-κB 轴限制 ILC3 产生 GM-CSF（*Nature Communications*，2025）
证据基础：全文（*Nature Communications*，2025；DOI: 10.1038/s41467-025-60969-x）

## 第一遍：研究方法与统计

### 两个结肠炎模型给出相反结论，摘要只留了一个

Fig. 1E、F 同时做了抗 CD40 与 DSS 两种模型，但功能实验（Fig. 2A–F）只在 Rag2⁻ᐟ⁻ 与 Rag2⁻ᐟ⁻Nos2⁻ᐟ⁻ 的抗 CD40 体系里展开；讨论第 3 段自陈 "Nos2 ameliorates anti-CD40- but not DSS-induced colitis"。一个基因敲除在两种经典模型里方向不同，等于说明该通路对上游刺激类型高度敏感，而摘要与标题只写 "Nos2 deficiency significantly aggravates anti-CD40-induced colitis"，把模型特异性收进了 "colitis" 这个大类词。读者从摘要拿不到"DSS 无效"这条同样重要的阴性结果。

### n = 3 的曼-惠特尼检验画不出 p < 0.05

Methods 的 Statistics 一节写明 "No statistical method was used to predetermine sample size, but the sample size used was based on the results from our previous studies"。据此各图 n 落在 3–8：Fig. 2B 体重每组 4 只、d3 结肠长度 8 只、d7 降至 4 只；Fig. 3B 的 NO MFI 每组 3 只并标为 Mann-Whitney U；Fig. 6P 的 NAC 滴定每组 3 只。双侧秩和检验在 3 对 3、无结（no ties）时，最小可达 P 恰为 0.10；也就是说 Fig. 3B 这类比较在数学上不可能达到图注所标的 \*p < 0.05。要么实际用了别的检验而未在图注更正，要么星号来自未说明的合并或单侧处理。无论哪一种，图注与统计方法已经对不上，而这类星号正是"NO 结合下降"这一核心观察的定量依据。

### 单细胞测序把细胞当成独立样本做卡方

Fig. 2G–J 用 scRNA-seq 把抗 CD40 小鼠结肠 LTi 细胞分成 5 簇，Fig. 2I 比较两基因型各簇比例，图注写 "two-sided chi-square test"，Fig. 2J 用 Fisher 精确检验。卡方/Fisher 的独立性假设要求每个计数单位相互独立，而这里每只小鼠贡献成百上千个细胞，细胞之间的相关性远高于随机。方法节没有交代测序用了几只小鼠、是否混样（pooled），因此簇 5 比例上升（Fig. 2I）究竟是基因型效应还是某一只小鼠的抽样波动，无从判断。同一问题也出现在 Fig. 2K 的分簇 Csf2 表达与 Fig. 2O 的 ECDF 上。

### 人体部分的切点 1.24 没有出处

Fig. 7G–K 是本篇唯一的临床证据：16 例健康对照与 22 例 UC 的结肠组织，用 ILC3 的 NO 荧光除以同标本 T/B 细胞荧光得到 rNOb。作者以 "rNOb > 1.24" 划出 high 组（n = 8）与 low 组（n = 14），再比较 Mayo 评分、Geboes 评分、粪钙卫蛋白与 CRP。全文没有说明 1.24 是预设的、来自对照分布的上限，还是在 22 例里试出来的最优切点；正文只写 "we noticed that a portion of these patients presented distinctly higher ... levels (rNOb >1.24)"。22 例样本、事后切点、再分两组做四次比较，这是典型的切点搜索：换一个阈值，8/14 的分组就会变成 6/16 或 11/11，P 值随之改变。切点若不预先注册，就不构成可重复的分层标准，"rNOb 可作为临床指标" 的推论因此缺少支点。

### 几十个比较，只有 RNA-seq 做了校正

Statistics 一节只给出四种检验的清单与 Prism v7，未提任何跨图的多重比较策略。以 Fig. 6 为例，B、D、J、N、P、R、S 七个小图各自比较 2–4 组，Fig. 7 又有 C、D、E、G、J 五处；同一批 ILC3 在 AA、HET0016、NAC、PDTC、TPCR 五种干预下反复检验 GM-CSF 百分比。唯一做了校正的是 RNA-seq 的 limma + Benjamini-Hochberg（Fig. 1C、Fig. 6F）。功能实验部分的 α 未受任何控制，单个 \*p 值在十几次比较中出现一两次，本身就落在期望假阳性范围内。

### 药理学工具承担了遗传学证据的角色

体内救援只用了 HET0016（10 mg/kg/日，Fig. 6D–I），体外用 100 μM。HET0016 是 20-HETE 合成抑制剂，对 CYP4A/4F 家族并不专一；作者自己的数据显示 Cyp4f13⁻ᐟ⁻ 细胞仍保留部分 NO 结合能力（Fig. 4J、K 的残余信号），提示还有其他 P450 参与。全文没有做 Cyp4f13⁻ᐟ⁻ 小鼠的体内结肠炎实验，讨论也承认 "future studies on Cyp4f13 deficient mice are still required"。于是"NO–Cyp4f13–ROS–NF-κB–GM-CSF"这条链在体内只由一种抑制剂串起来，抑制剂脱靶与剂量效应无法与机制效应分离。

### 生物学重复与技术重复没有分开

多处图注写 "Data are representative of two ... or at least three ... independent experiments"，但未说明一次"independent experiment"是几只小鼠、几个复孔。流式图给出的 n 是"每组 3–8"，既可读作 3–8 只小鼠，也可读作 3–8 次独立刺激的孔。对 Fig. 5A（Cyp4f13⁻ᐟ⁻ 的 GM-CSF 百分比，n = 4）这类关键比较，n 的含义直接决定结论强度，而文中没有一处把它说清。

DeepSeek
