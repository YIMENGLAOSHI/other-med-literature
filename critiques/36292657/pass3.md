# 肥胖研究的多学科进展（*Genes*，2022）
证据基础：全文（*Genes*，2022；DOI: 10.3390/genes13101772）

## 第三遍：写作、报告规范与可复现性

### 摘要里的三个流行病学数字，配对关系断了

摘要中段的原句是："According to Chinese standards, the latest national prevalence estimates for 2015–19 are 6.8% and 3.6% for children under 6 years of age, 1% and 7.9% for children and adolescents aged 11 to 17 years of age, respectively. Adults (≥18 years of age) were 34.3% overweight and 16.4% obese."

问题在"respectively"落在句末、却没有任何一处说明每组两个数字哪个是超重、哪个是肥胖。6.8% 与 3.6% 的先后顺序与 1% 与 7.9% 的先后顺序相反（若前者是超重/肥胖，则 11–17 岁组的超重率 1% 低于肥胖率 7.9%，与常识相反）；年龄段从"6 岁以下"直接跳到"11 至 17 岁"，7 至 10 岁整段缺席；"latest national prevalence estimates for 2015–19"也没有给出调查名称。一句话里出现三处口径断口，而这句话是全篇唯一一组中国数据。

### 同一节开头与结尾给出相反的效能排序

第 6 节第一句是"The most important therapies are diet and lifestyle intervention, which require support and help based on sports, medicine and nutrition."三段之后变成"Drug therapy is the most direct and effective way to lose weight."再往后是"Bariatric surgery is an established and effective part of weight loss management for morbidly obese patients."

"most important""most direct and effective""established and effective"三个最高级在同一节内指称三种不同手段，没有一处给出比较依据（没有头对头试验、没有网络 meta 分析、没有按 BMI 分层的效应量）。读者读到的不是排序，而是三次各自成立的强调。这种写法在综述里尤其危险，因为读者往往只摘取其中一句引用。

### 段落顺序让一个指代悬空，还把一个术语写坏了

运动段落的末尾突然出现一句："Rapid and large-scale muscle and fat free weight loss may also lead to malnutrition and osteoporosis. Therefore, attention should be paid to body composition such as muscle-fat distribution and bone health. Both should be examined at least 2 years after surgery [115]."

这句话出现在减重手术被介绍之前整整一段，而"Both"没有明确的先行词（按语义应指肌脂分布与骨健康，但句法上最近的复数名词是 body composition 与 bone health 的并列）。同时"muscle and fat free weight loss"是坏句：若读作"肌肉与去脂体重丢失"，应为 fat-free mass；若读作"肌肉与脂肪的丢失"，则"fat free"三词无法安放。读者必须自行重建原意，而这句恰恰是术后随访建议，不是修辞。

### 缩写的定义与使用不对齐

"hemoglobin A1c (HbAlc)"——括号内把 A1c 写成了 AlC（小写 L 代替数字 1），而同一缩写此后只出现这一次，属于定义了却不使用。"Elevated saturated fatty acids (LCSFAs) associated with dyslipidemia can impair mitochondrial transport, depolarize the 1-Methyl-4-phenylpyridinium (MPP), induce ATP loss and provoke neuronal apoptosis"——句首说的是饱和脂肪酸，括号给出的缩写 LCSFAs 与"饱和脂肪酸"的首字母不符，句中"depolarize"的宾语又变成了 1-甲基-4-苯基吡啶（MPP，一种线粒体毒素），线粒体膜电位本身消失了。一句话里三个概念互不衔接，读者无法还原原始机制。

同类问题还有"CATs"（complementary and alternative therapies）与紧接着的"NCCAM"分五类的表述，"XJXGF"（xin-ju-xiao-gao-fang）在括号外再未使用，以及"DPN""CAN""DR"三个糖尿病并发症缩写在同段密集出现而只有部分给出全称。

### 参考文献表存在一处编号错位

参考文献按编号排列，但第 95 条（Jin, H.Y.; Park, T.S. Role of inflammatory biomarkers in diabetic peripheral neuropathy）的条目被排到了第 119 条之后，其编号"95."孤零零地出现在该页文字块的末尾。同一页上方第 96 至 119 条的条目连续排列，读者按编号顺序检索时会在 94 与 96 之间找不到 95。

对一个正文用方括号编号引证 130 次的文本，编号与条目的错位会直接破坏可核查性：任何想核对 [95] 的人，必须先发现它被挪到了别处。这不是排版洁癖——引用编号是这类文本唯一的定位系统。

### 数据可得性声明与文本性质不匹配

文末的 Institutional Review Board Statement、Informed Consent Statement 与 Data Availability Statement 一律写"Not applicable"。对一篇不含原始数据、不涉及人体的综述，前两项写"Not applicable"是正确的；但第三项不同：综述的"数据"就是它的文献集合与筛选结果，写"Not applicable"等于放弃了唯一可共享的东西。与之配套的还有 Funding 段只列出两个编号（National Key Research and Development Program of China 2020YFA0803801 与 National Natural Science Foundation of China 81873568），未说明资助方在选题、检索或撰写中是否有角色；Conflicts of Interest 只有一句"authors declare no conflict of interest"，而本文主题覆盖减重药物、手术与多类商品化补充剂。

## 版本与同行评审状态

本文在元数据中没有 peer_reviewed 记录，无法据元数据判定评审类型。所据文本是出版方 PDF：每页带"Genes 2022, 13, 1772"页眉、页码（1 of 14 至 14 of 14）与 DOI 页脚，首页含 MDPI 的 Citation 块、Academic Editor（Xi Fang）、Received 25 August 2022、Accepted 27 September 2022、Published 30 September 2022 四项日期，可确认为 MDPI 排版后的出版版本，而非接收稿。由此可算出自投稿到接收 33 天、接收到上线 3 天。期刊的同行评审类型（开放评审／单盲／双盲）在正文中未作任何交代，评审意见与作者答复亦未随文发布，故评审过程无法核实。正文未提及预印本、勘误或版本更新，本批判也未能从该 PDF 内确认是否存在后续更正。

### 无法核实（需补充材料）

中国 2015–19 年患病率数据的调查名称与超重／肥胖的分别赋值；三个最高级判断的比较依据（头对头或网络 meta 分析）；"Both should be examined"所指的两项指标与随访方案；LCSFAs 的全称与"depolarize"的对象；参考文献 95 的编号错位是排版事故还是引用删改残留；资助方在综述选题与撰写中的角色；是否存在预印本、勘误或更新版本；同行评审类型与评审报告——正文与可见材料均未提供，本批判无法核实。

DeepSeek
