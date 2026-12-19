# Hippo-YAP 信号经调控超级增强子形成控制小鼠胚胎干细胞的谱系分化（*Nucleic Acids Research*，2020）
证据基础：全文（*Nucleic Acids Research*，2020；DOI: 10.1093/nar/gkaa482，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 一处图号与内容对不上

`## YAP promotes Med1 condensates in Mst KO ESCs through phase separation` 一节写"Knockdown of YAP in Mst KO ESCs significantly reduced Med1 sphere number compared to control knockdown (Figures 3I and 5A)"。Figure 5A 确实是 Med1 斑点的 3D-SIM 图像与球体渲染，但 Figure 3I 按图注是"Western blot showing protein level of YAP in YAP knockdown Mst KO ESCs"，即敲低效率的验证，不含任何斑点计数。把 3I 与 5A 并列作为"球数减少"的依据，会让按图核对的读者找不到对应数据。同一篇里 Figure 4J 又是"Western blot … in WT, Mst KO and Mst/YAP double KO ESCs"，即敲除而非敲低——三处图注指向三种不同的干预，正文却用同一套说法串起来。

### 敲低与敲除两套工具混用，正文不区分

本文实际用了两种 YAP 失活手段：慢病毒 shRNA 的稳定敲低，与 CRISPR/Cas9 双 sgRNA 加单克隆筛选的敲除（"we knocked out YAP in Mst KO ESCs by CRISPR/Cas9 system with two distinct sgRNAs and generated five lines by picking single colonies"）。两者在残余蛋白、脱靶与细胞适应上完全不同，但正文多处混用："Stable knockdown of YAP by lentivirus expressed shRNA can efficiently rescue Mst KO ESC phenotype"用的是敲低，而补充图 S8 的一系列 H3K27ac ChIP-seq 用的是敲除克隆。摘要只说"knockout (KO) of Mst1 and Mst2"，对 YAP 的干预方式完全未提。读者无法判断哪一条结论由哪一种工具支持，也无法判断敲除克隆是否因长期培养而产生了与 YAP 无关的表型漂移。

### 图注只给星号档位，不给检验与 n 的来源

Figure 1E、Figure 3H、Figure 3J、Figure 4I 的图注格式统一为"Error bars represent standard deviations (n = 3)… Statistically significant differences are indicated (*P < 0.05; **P < 0.01; ***P < 0.001)"，没有一处写明用了哪种检验。方法部分只在 ChIP-qPCR 那一节写了"Student's t-test was used to calculate the statistical significance"，而正文的 qPCR 比较多达数十组，其中既有两组比较也有多组比较，是否全部用 t 检验、多组时是否校正，均未交代。Figure 5B 的共定位定量写明了"ROI is chosen in five different nuclei"，这是本篇图注中最诚实的一处，但仍未说明这 5 个核来自几次独立实验，也没有给出组间比较的统计。补充图 S8 的图注同样只描述内容而不给 n，而该组图承担的是"YAP 缺失降低 SE"这一最关键的因果证据，读者无法判断它来自一个克隆还是五个克隆的重复。

### 动物伦理与品系来源都没有交代

全文使用 E3.5 小鼠囊胚、MEF 饲养层与活体交配获取胚胎，但没有出现任何动物实验伦理批准号、动物使用协议或福利声明。这在 2020 年的 NAR 已属明显缺项。与此相关的是品系来源：Mst1/Mst2 敲除小鼠是本文的关键材料，正文只写了交配方式，没有写该品系的来源、背景纯化代数或赠送者，而作者名单中恰好有来自 Cam-Su Genomic Resource Center 的合作者，读者本可以从一句来源说明中确认材料的可追溯性。

### 数据与代码：给了一半

加分项是明确的：全部高通量数据存放在 GEO（GSE129721），ROSE 的命令行放到了公开仓库（https://github.com/ZJRen9/ChIP-seq_and_ROSE-superEnhance_pipeline），抗体与 sgRNA、引物列在 Supplementary Table S1，3D-SIM 的采集参数（z 步长 0.125 μm、五相位三角度、每平面 15 张原始图、折射率 1.516、25°C）写得比多数论文细，这些参数确实能让另一个实验室复现成像条件。不足的是：ChIP-seq 的峰表、差异峰表、SE 坐标与模块归属只以补充表形式存在，没有与代码同仓交付；RNA-seq 的定量矩阵与差异分析脚本没有公开；而 SE 调用的参数（ROSE 的 stitching 距离、TSS 排除窗口）在正文中完全缺席。对一篇以"SE 重塑"为核心结论的文章，SE 坐标表是最该随代码一起交付的东西。

### 数字的三套口径与两个基因名

SE 数目在文中有三种表述：`## YAP directs the formation of new super-enhancers in Mst KO ESCs` 一节写"WT and Mst KO ESCs had 514 common SEs as well as 92 and 99 unique SEs respectively"；同节写"about 48% of previously reported SEs were bound by YAP"（分母是 231 个已报道 SE）；双敲部分写"YAP bound more than two third of total SEs in Mst KO ESCs"。三个分母分别是本文调用的 SE、文献报道的 SE 与双敲后的 SE，正文没有给出一张汇总表，读者只能自己在三套数之间换算。讨论中"About 2 fold of YAP bound sites are created by Mst KO"与结果中的 491（WT 独有）对 4216（Mst KO 独有）也不是同一个倍数关系——后者接近 8.6 倍，"约 2 倍"对应的是含共享位点的总数比。基因名方面，"Errb3"（应为 Erbb3 或 Esrrb）与"Frmad6"（同段前文写作 Frmd6）各出现一次，属于需要更正的符号错误。

## 版本与同行评审状态

本文元数据中没有 peer_reviewed 记录；所据文本为 PMC 正文 HTML（DOI 已回验与 metadata 一致），不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法据版式判断其为出版方定稿还是接收稿。正文未交代期刊采用的同行评审类型，文本中也没有审稿意见、作者答复或编辑决定记录。文中未见预印本、勘误、更正或版本更新的声明，是否存在这些记录无法核实。可确认的是：资助信息（2018YFA0107200、2018M633219、31970674、31771446、201904010181）、利益冲突声明（None declared）与 NAR 的 Contributor Information 板块均完整，数据已存入 GEO（GSE129721）。

DeepSeek
