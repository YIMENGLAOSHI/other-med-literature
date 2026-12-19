# 水介导白纹伊蚊成蚊对低零下温度急性暴露的强保护（*PLoS Neglected Tropical Diseases*，2019）
证据基础：全文（*PLoS Neglected Tropical Diseases*，2019；DOI: 10.1371/journal.pntd.0007139，PMC 正文 HTML）

## 第一遍：研究方法与统计

### 一杯装 60 只，n = 3 指的是杯子还是蚊子

`Subzero temperature exposure` 一节写"3 groups of 20 adult mosquitoes ... were immobilized by CO2 and then transferred to a disposable 100ml-plastic cup with (treatment) or without (control) dechlorinated tap water (50 mL)"，图注则写"N = 3 groups of 20 adult mosquitoes for each data point"。这里有两层不确定。第一层，60 只蚊子被放进同一个 100 mL 杯里，它们的存活不是彼此独立的：杯内位置、是否被水淹没、是否压在杯壁，都是共享的；把 60 只当成 60 个观测会严重高估精度，把 3 个杯当成 3 个观测则才是保守的做法，而正文没有说明用的是哪一种。第二层，"for each data point"意味着每个时间点另取一杯 20 只，还是同一批杯在不同时间点逐只取出——两种设计下存活率的含义不同（后者随时间累积死亡，前者是各自独立的暴露批次）。以 1 小时为间隔、最长 8 小时的暴露计，单是 -9 °C 一档就需要九个时间点，正文没有交代这九个点用了多少只蚊子、这些蚊子是否来自同一批孵化。

### LT50 是怎么算出来的，正文没有交代

Table 1 给出三档温度的 LT50（292.2 ± 6.56、184.3 ± 2.06、106.5 ± 7.89 min）与对应的 P 值，但方法一节只说"Comparison of LT50 ... were conducted using Student's t-test"。LT50 是一个从存活曲线拟合出来的参数，标准做法是 probit 或 log-logistic 回归并给出 95% 置信区间；本文没有说明拟合模型、没有给置信区间，只给了一个均值 ± 标准误，再对这个均值做 t 检验。以每组 3 个重复计，t 检验的自由度是 4，而 Table 1 与 Table 2 里出现的 P 值小到"< 5.0×10–7""< 5.0×10–8"。在 3 对 3 的比较中要得到这样的 P 值，两组的方差必须小到几乎为零；这提示重复之间可能并非独立（例如同一个杯分三次读数），或者 P 值来自另一种计算方式。无论哪种，读者都需要知道确切的检验对象。

### 水温和气温不是同一个暴露量，而"暴露时长"始终没有被定义清楚

`Water temperature monitoring` 一节写"the water temperature would reach subzero and iced within 55, 45 and 25 min, respectively. After that the temperature of ice kept at a relative high level of -2, -3 and -5°C for 6, 3 and 2 h, respectively"。这意味着"在 -19 °C 下暴露"的蚊子，前 25 分钟处在从室温降到冰点的水里，随后 2 小时处在 -5 °C 的冰中，最后才真正接触 -19 °C 的空气。作者对此是自觉的，Table 1 用 § 号给了一个"扣除降温时间后"的倍数（2.7、2.3、2.0）。但这个扣除的做法本身需要说明：它扣掉的是"水从室温降到该高零下温度所需的时间"，而蚊子在这段时间里并非处于无效状态——它们一直在承受从室温到冰点的降温，这正是 RCH 可能被诱导的窗口。也就是说，扣除法把"有保护作用的降温过程"当成了"空白时间"减掉，得到的 2.0–2.7 倍是一个偏保守但逻辑上不干净的估计。

### 声称诱导了 RCH，却没有做 RCH 的经典实验

`A rapid cold-hardening response ... was induced when exposed to low subzero temperature with water` 一节的推理是：水的降温速率是"about 0.42 to 0.95 oC/min"，落在文献报道的 RCH 诱导速率范围内，且存活率高于直接把蚊子放到 -2 至 -5 °C 的对照组，因此"RCH response was induced"。RCH 的操作性定义是一次温和的预处理（例如 0 °C 放置 1–2 小时）能显著提高随后致死低温下的存活，且这种提高在去掉预处理后消失。本文没有做这样的分组：没有"先 0 °C 预处理再 -15 °C"与"直接 -15 °C"的对照，也没有测预处理后是否出现甘油或 Hsp70 的时相变化与之对应。它的证据实质是"存活率高于按对照组外推的预期"，这是间接推断，不是 RCH 的演示。作者自己在讨论里也只用"might be induced"这种措辞，与节标题里的陈述句不一致。

### 甘油 6.2 μmol/只 这个数字需要核对单位

`Glycerol and glucose levels in adult Ae. albopictus` 一节的正文写"the glycerol level of mosquitoes exposed to low temperature with water was 6.2 μmol per mosquito"。按甘油分子量 92 计，6.2 μmol 约为 570 μg；一只 3–5 日龄白纹伊蚊的湿重约 2 mg，570 μg 相当于体重的四分之一以上。对耐冻昆虫的越冬期这是一个可以讨论的量级，但对一种被本文定义为"freeze-intolerant"的蚊虫、且只经历了数小时暴露，这个数值高得需要复核。文中没有给出标准曲线的范围、稀释倍数与换算过程（只写"diluted 1:100 v/v"），也没有给出每只蚊子的湿重。若单位应为 nmol 或 ng，则全文关于"甘油大量积累"的量化结论都要重写；这不是吹毛求疵，因为甘油是本文分子机制部分的核心证据。

### 适合度实验的分母不对等，产卵量的统计单位也没说

`Fitness determinants` 一节写"3 groups of 30 adult mosquitoes with 3- to 5-day-old were cold exposed to -9 oC with water for 3 to 5 h"，对照是"Control groups of 90 female mosquitoes without cold exposure"。冷暴露组共 90 只（3 × 30）、对照组 90 只，数目相同，这一点是合理的；但图注又写"N = 3 groups of 30 adult mosquitoes were cold exposed and 30 blood-fed mosquitoes were individually reared and laid eggs"，即产卵量来自 30 只单只饲养的雌蚊，而对照组是否同样为 30 只、如何从 90 只中选出，正文没有交代。产卵量的比较单位是"每只雌蚊"，若冷暴露组只有 30 只中存活并吸血的那部分进入产卵统计，那么这一子集是经过生存筛选的，与对照组不可直接比较——能活下来并吸到血的个体本来就是更强壮的。这一层选择效应在正文中完全没有被提及。

### 无法核实（需补充材料）

每个温度-时间点的实际蚊数与杯数；LT50 的拟合模型与置信区间；每个 P 值对应的检验与自由度；甘油的换算过程与每只蚊湿重；冷暴露组与对照组在产卵统计中的实际只数；蚊子批次的孵化日期与是否跨批重复；小鼠供血的伦理批准。以上信息在正文与可见补充材料中均未给出。

DeepSeek
