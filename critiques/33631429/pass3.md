# DEBKS：检测差异表达环状 RNA 的工具（Genomics, Proteomics & Bioinformatics，2022）
证据基础：全文（Genomics, Proteomics & Bioinformatics，2022；DOI: 10.1016/j.gpb.2021.01.003）

## 结构

Introduction、Method、Results、Discussion 之后是 Data availability、Competing interests、References、Supplementary material，并附 CRediT 作者贡献声明。对工具论文而言，这个骨架够用；缺的是独立的小节交代软件依赖、运行环境与性能（时间、内存），而这些恰是用户最关心的信息。全文没有任何运行时间或内存占用的数字，"streamline" 这一说法因此没有量化支撑。

## 图注与面板编号的呈现

本文本中多处图注被排成一级标题（例如 "Distribution of DECs in public RNA-seq data A. Average ψ..."、"DEBKS shows higher TPR and AUROC than CircTest and FET under various group variances and junction counts"），正文与图注的层级被压平。这在抓取转换中常见，不应算作者过错；但它带来的实际影响是：读者难以分辨哪一句属于图注、哪个面板对应哪个 n。图注中给出的信息本身也不齐：模拟图只写 "5% FPR" 与 SD 梯度，未给每个条件下的重复次数与随机种子。

## 统计标注的一处硬错

小鼠脑 RT-qPCR 的图注写 "*, P < 0.1; **, P < 0.05; ***, P < 0.01"。把 0.1 作为最低一档显著性，无论是否有意，都会让读者在只看到星号时高估一致性。工具论文的验证图通常只标 P<0.05 与 P<0.01 两档；这里多出的一档需要说明理由，文中没有。

## 代码、数据与环境

这一层是全篇最扎实的部分：源码在 GitHub（yangence/DEBKS），模拟数据的生成脚本一并公开，小鼠 MCAO 的 RNA-seq 原始数据存入国家基因组科学数据中心的 GSA（CRA002696），引物序列在 Supplementary Table S1。缺的是：软件版本号与发布标签（读者无法确认所用版本与文中一致）、依赖项（STAR、CIRI2、CIRCexplorer2、CIRI-full、rMATS 的具体版本只在 Methods 里零散出现）、以及一张可一键复现的容器或 conda 环境文件。对 2022 年发表的工具，这些已是通行要求。

## 动物实验的报告

Methods 写 "Transient focal ischemia of three male mice (C57BL/6, 6-to 7 weeks old, 21 ± 1 g)"，手术在异氟烷麻醉下经血管内线栓完成。按 ARRIVE 对照：品系、周龄、体重、性别、麻醉、模型方法都有；缺随机化、术者盲法、剔除标准（如线栓失败、出血）、人道终点与饲养条件。3 只动物是本文唯一的体内样本，其原始测序数据虽已公开，但每只动物的梗死体积或神经功能评分未报告，读者无法判断模型是否成功。

## 伦理声明

动物实验写明经 "the laboratory animal welfare ethics committee" 批准，未给批件编号与批准机构全称。这在 2022 年已属常见缺口：无编号意味着第三方无法核验审批范围是否覆盖 MCAO 手术与取材。

## 版本与同行评审状态

本文本取自 PMC 收录的 GPB 全文 HTML，对应第 20 卷第 3 期（2022 年）549–556 页的发表版本；DOI 中的年份为 2021，说明在线发表早于纸本。评审轮次、审稿人、编辑决定无法从文本核实；GPB 是否公开评审记录、本文有无更正或撤稿同样无法核实。文首无预印本标识，Supplementary material 仅给出 DOI 链接，未列文件清单与版本日期。

## 领域报告惯例

生物信息工具论文的通行报告要素包括：输入输出格式、依赖与版本、运行时间与内存、测试数据登录号、评价指标定义（TPR、FPR、AUROC 的判定规则）、以及阴性结果与失效场景。本文在输入输出、依赖（部分）、测试数据与指标定义上达标；在性能基准、版本管理、失效场景（例如低深度、无线性转录本、重复数不足）三方面不足。Discussion 提到了两类失效场景（无线性对应物的基因间 circRNA、亚型水平定量），这一点值得肯定。

DeepSeek
