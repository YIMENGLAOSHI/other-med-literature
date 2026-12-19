# 感染三重 Wolbachia 的白纹伊蚊雄蚊释放前的最佳冷冻处理条件（*PLOS Neglected Tropical Diseases*，2020）
证据基础：全文（*PLOS Neglected Tropical Diseases*，2020；14(9): e0008561；DOI: 10.1371/journal.pntd.0008561）

## 第三遍：写作、报告规范与可复现性

### 实验设计的关键参数未充分报告

Methods 节对冷冻实验的设计描述相对完整，但仍有几个关键参数缺失：

（1）雄蚊的日龄——Methods 说"Two-to-three-day-old IHC male adults"（冷冻实验）和"male pupae were used for chilling experiments while both HC and GUA strains were used for competitive mating experiments"（竞争实验），但 2-3 日龄的雄蚊是刚羽化还是羽化后已经交配过？日龄对雄蚊活力影响很大；
（2）每个处理组的雄蚊来源——是同一批次羽化、同一饲养条件的雄蚊，还是多个批次混合？6 个重复是同一批雄蚊分成 6 份，还是 6 个不同批次？;
（3）冷冻时雄蚊的容器——Methods 提到 petri dish（直径 10 cm × 1 cm），但没说每个 dish 放多少只雄蚊、雄蚊是散放还是堆叠、有没有盖盖子。这些细节直接影响冷冻效果。

### 存活率定义模糊且可能系统性低估

Methods 写"The males that could not escape from the petri dishes were considered to be dead and their number was counted"——冷冻后把雄蚊放回 27°C，"2 h later"不能飞走就算死亡。但：

（1）2 h 是一个固定时间点，没有说明不同冷冻时长后是否需要不同的恢复时间（冷冻 24 h 的雄蚊恢复时间更长是合理的）；
（2）"不能 escape"的定义不精确——雄蚊爬到 dish 边缘但不飞算不算？雄蚊在地面爬行算不算？这些需要明确；
（3）没有做对照实验验证 2 h 恢复后"不能飞走"的个体在 24 h 后是否真的死亡——有可能只是恢复慢。

### 竞争交配实验的观察指标

Methods 写"Either post-chilled IHC or HC males competed with wild-type Ae. albopictus GUA strain males for copulation with GUA females"，但没有给出：（1）在 1 h 竞争后，作者用什么指标来估计交配成功率——解剖雌蚊的受精囊？还是观察到的交配次数？（2）每个笼子里放多少雌蚊、多少雄蚊？Methods 说"competitive ratio was performed at 1:1 of sterile to fertile males (IHC/HC males: GUA males: GUA females = 1:1:1)"——但没有给出具体数量（例如 50 只每种？）；（3）观测时长是多久——30 min？1 h？2 h？

这些参数缺失导致竞争交配指数（C 值）的计算无法独立复现。

### Semi-field 释放-回收实验的环境参数

Methods 说"two semi-field rooms"用来做释放-回收实验，"room 1 as control（冷冻 0 h）and room 2 as treatment（冷冻 5°C 3 h）"，但没有给出：（1）两个 room 的物理尺寸（长×宽×高）；（2）room 内的环境条件（温度、湿度、光照强度、是否有植物、是否有食物/糖源）；（3）每个 room 放了多少雄蚊（Methods 说"approximately 8000"，但重量估算 1000 males ≈ 1.0 g——这个重量基准是怎么建立的？）；（4）回收用的 Biogents-Sentinel trap 有几个、放置位置在哪里（room 中心还是角落）、离释放点多远。

### 运输模拟实验的方法不可见

Abstract 提到"Transportation with chilling temperatures fluctuating from 8 to 12°C has no negative impact on the survival of IHC males"，但正文只在 Results 里给了一句话的描述，Methods 里没有单独一节讲运输模拟实验——温度波动是怎么产生的？波动周期多长（例如 1 h 8°C、1 h 12°C 交替）？运输时间多长？雄蚊是被放在什么容器里（压缩高度多少）？对照组（恒温）的条件是什么？

### 伦理许可

PLOS NTD 要求所有涉及动物的实验必须有伦理委员会批准号。本文做了雄蚊的实验，Methods 里没有提到是否有相关的动物实验伦理许可——昆虫实验的伦理要求因期刊而异，但 PLOS 系列通常要求给出批准号或说明昆虫不在哺乳动物伦理的覆盖范围内。

### 作者归属与利益冲突

作者信息中 "ZX and XW are affiliated with Guangzhou Wolbaki Biotech Co., Ltd."（正文中 Wolbaki 同时也是雄蚊饲养的供应商——"fed daily on the diet (Wolbaki, Guangzhou, China)"），这意味着两位作者与实验所用的试剂/材料存在经济关联。Competing interests 部分说"This does not alter our adherence to all PLOS policies on sharing data and materials"，但没有声明 Wolbaki 是否资助了研究、是否影响了实验设计或结果解读。

### 版本与同行评审状态

本文元数据中无 peer_reviewed 字段记录。所据文本来自 PLOS Neglected Tropical Diseases 出版方 PDF，页眉标注"Zhang et al. PLOS Negl Trop Dis 14(9): e0008561"与 DOI 10.1371/journal.pntd.0008561，可确认是最终出版版本而非接收稿。PLOS 系列期刊通常采用单盲同行评审，且要求审稿人披露利益冲突；本文正文中未声明评审模式，无法直接核实是否为开放评审。接收日期 2020 年 1 月 19 日、接受日期 2020 年 7 月 4 日，从接收到接受长达约 5.5 个月，说明可能经历了多轮审稿；当前 PDF 中未见勘误、更正或版本更新的痕迹。

DeepSeek
