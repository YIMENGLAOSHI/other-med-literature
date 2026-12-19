# TRPV4 表达上调恢复老龄大鼠肠系膜动脉受损的血流依赖性舒张（*Scientific Reports*，2016）
证据基础：全文（*Scientific Reports*，2016；DOI: 10.1038/srep22780）

## 第三遍：写作、报告规范与可复现性

### 同一句话里的"60%"指的不是同一个基准

Methods 写 "the artery was precontracted to approximately 60% of its initial vessel diameter by using 1–3 μM phenylephrine"，Fig. 1 与 Fig. 3 的图注却写 "Vessels were preconstricted with phenylephrine (Phe) to approximately 60% of the preconstricted diameter"。前者是相对初始内径，后者字面上是相对"已经预收缩后的直径"，逻辑上自我循环。预收缩水平直接决定随后的舒张百分比，这个基准在方法节与三处图注之间不统一，读者无从判断各图曲线是否可比。同一类问题还有 "Values are mean ± SE" 与 "Values are means ± SE" 在相邻图注间混用，"4α -PDD" 在正文中带着不该有的空格（应为 4α-PDD），这类排版噪声在 PDF 抽取后尤其密集。图注本应是读者唯一的操作定义来源，三张图的预收缩基准却互不一致，这在方法学上不是笔误而是定义缺失。读者若按图注复现，会得到与作者不同的预收缩水平。

### 上标引用序号在讨论中串成一团

讨论有一句 "Multiple TRP channels participate in flow-induced Ca²⁺ influx, including TRPV4 2,6,19,20, TRPP2 26, TRPV4-TRPC127, TRPV4-TRPP28,28 and TRPV4-TRPC1-TRPP29"。其中 "TRPV4-TRPP28,28" 把文献号 8 与 28 挤在一起，读作"文献 28"或"文献 8 与 28"都成立；"TRPV4-TRPC127" 同样把 "TRPC1" 与文献号 27 粘连；"TRPP2 26" 后缺一个逗号就与主语断开。这类上标错位在双栏 PDF 抽取后几乎无法避免，但本文有 31 条参考文献、正文引注密集，读者若想核对某条综述性论断该查哪一篇，实际上做不到。文末参考文献表本身是完整的，问题只在正文编号的可解析性。对于一篇把"多种 TRP 通道均参与"作为立论背景的文章，这一句恰好承担了"为什么只研究 TRPV4"的辩护功能，编号不可解析会削弱该辩护。文末 31 条文献本身著录规范，问题完全出在正文与文献表之间的对位。

### 精度与措辞的粒度前后不一

Results 中 "greatly reduced"、"strongly reduced"、"markedly decreased"、"nearly absent" 四种说法并用于同一量纲的效应，读者无法据此估计差别幅度；真正量化到数字的只有 "98% of cells were of endothelial origin" 与 "1.0 × 10⁷ copies" 两处，而前者还只是纯度、后者只是病毒用量。统计报告全篇停留在 "*P < 0.05"，八张图没有一处给出精确 P 值、效应量或置信区间。对以"差异是否存在"为主的小样本研究，阈值化报告会让读者高估复现概率——当 n 在 4–7 之间时，单个离群点就足以跨过 0.05，而图注对此没有任何提示。同一篇文章里"平均值 ± SE"与"平均值 ± SD"如果混用，误差线的视觉长度会差出近一倍，读者仅凭图形无法判断。误差线的定义应写进每一张图的图注，而不是只写在 Methods 的一句总述里。

### 补充材料与正文的对位只做了一半

正文引用了 "Supplementary Fig. 1"（vWF 鉴定）、"Supplementary Fig. 2A"（GFP 荧光）、"Supplementary Fig. 2B,C"（转导后表达）与 "Supplementary Fig. 3"（高钾收缩），但所据文本只有 "Supplementary information accompanies this paper at http://www.nature.com/srep" 一句，没有补充材料清单、图注或文件名。Fig. 2 与 Fig. 3 的图注结构完全平行（代表性曲线、峰值汇总、统计说明三段式），却没有任何交叉引用说明两者是否同一批血管、同一只鼠；复现者无法据此重建实验批次，也无法判断同一动物是否被重复计入多张图。补充材料若确实存在，应给出每张图的原始记录编号，这一点在本文中完全缺失。Fig. 4B 与 Fig. 6 的柱状图各点若来自同一批动物，误差线的含义就与独立重复不同。

### 抗体与试剂信息不足以重建实验

免疫印迹只写 "anti-TRPV4 antibody (1:200, Santa Cruz)" 与 "β-tubulin (1:200, Santa Cruz)"，没有货号、批号与稀释缓冲液；免疫荧光用 1:100，同样无货号。钙成像写 "10 μM Fluo-8/AM and 0.02% pluronic F-127 for 30 min"，但未给灌流速度、剪切应力的计算式（仅写 "approximately 5 dyne/cm²"）与温度控制。反过来，压力肌动图给出设备型号 "Danish MyoTechnology, Denmark, model 110P"、软件 "MyoView version 1.1 P, 2000" 与平衡时间，写得比分子试剂细得多——报告完整度在方法之间明显不均衡，最关键的抗体反而最含糊。抗体的货号与批号是复现 Western blot 的最小信息集，缺失时第三方即使拿到同一批细胞也无法判断条带位置是否可比。同样缺失的还有第二抗体的种属与偶联物，这些细节决定了信号强度是否可跨膜比较。

### 没有数据可得性声明，原始记录无处可查

全文没有 Data availability 段落，也没有说明压力曲线、钙成像时间序列、免疫印迹原图是否可获取；补充材料仅以链接形式出现。以 2016 年 *Scientific Reports* 的体例，图像与原始曲线的公开并非强制，但对一篇结论依赖"幅度差"的生理学论文，缺原始轨迹意味着第三方无法复核峰值读数与基线拟合，也无法检验"nearly absent"这一判断的边界。相对可查的是伦理与资助：动物方案由安徽医科大学动物实验伦理委员会批准，资助含国家自然科学基金 30800384、81371284、81570403 与安徽省自然科学基金，信息完整。

### 无法核实（需补充材料）

补充材料 Fig. S1–S3 的实体内容；TRPV4 与 β-tubulin 抗体的货号与批号；剪切应力的计算依据；灌流与温度控制参数；原始压力曲线与钙成像序列；各图 n 的统计单元；数据可得性安排；评审记录——以上均无法核实。

## 版本与同行评审状态

元数据没有 peer_reviewed 字段，本批判不把"已经同行评审"当作来自元数据的事实。所据文本是出版方 PDF 的抽取形态：双栏排版、页脚保留 "Scientific Reports | 6:22780 | DOI: 10.1038/srep22780" 与页码 1–11，正文含摘要、引言、五个结果小节、讨论、Methods、致谢、Author Contributions、Additional Information 与 31 条参考文献，结构完整；但图注与正文因分栏被切成短行，上标与单位符号（如 "4α -PDD"）已失真，图内坐标与刻度未进入文本，因此不能断言与出版方版面逐字一致。文本给出 "received: 25 October 2015 / accepted: 23 February 2016 / Published: 07 March 2016" 三个日期，说明经过编辑流程；但全文没有编辑姓名、评审人致谢或评审报告链接，评审形式与深度无法确认。是否存在预印本、勘误或版本更新，文本未提及，同样无法确认。

DeepSeek
