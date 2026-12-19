# 糖酵解酶 HK2 磷酸化 nSMase1 促进星形胶质细胞外泌体生成并加重急性缺血性卒中损伤（*Advanced Science*，2025）
证据基础：全文（*Advanced Science*，2025；DOI: 10.1002/advs.202501894，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注的交叉引用指错了面板

Figure 2 的图注最后两条是 "M) Representative immunofluorescence images of Flot+ ILVs ... N) Quantity statistics of Flot+ ILVs in (J)"——N 是 M 的定量，却写成引自 (J)，而 (J) 是细胞培养上清外泌体标志物的定量。同类错位在 Figure 7 更明显：图注写 "F,G) The statistical analysis of exosomal concentrations in CSF (E) and plasma F)"，把 CSF 指向 (E)，而 (E) 是 AAV9 感染皮层与 GFAP 共标的荧光图。这类错位不是排版噪声：读者若按图注回查原始面板，会拿到完全不同的测量对象。

### 密度梯度的数字与自述的收集窗口互相矛盾

"Result" 首个段落写分离所得外泌体密度 "ranged from 1.122 to 1.223 g mL−1, aligning with the established exosomal density range of ≈1.13–1.19 g mL−1"，而 "Density Gradient Ultracentrifugation" 一节写梯度由 1.054、1.079、1.127、1.223 g mL−1 四层构成、只在 "the range of 1.13–1.19 g mL−1" 内分成六个组分收集。按方法描述，1.122 与 1.223 两端都落在收集窗之外，无法同时出现在"所收集外泌体"的密度区间里。要么区间数字抄错，要么收集策略与描述不符，二者都会影响"分离到的是外泌体而非其他囊泡"这一前提，需要在版本更新时更正。

### 术语与拼写在同一篇内不统一

同一种手术在正文出现两种写法："following MACO surgery" 与通篇的 MCAO；神经功能评分在正文写 Bederson，在 Figure 7H 的图注写 "The Berdeson's neurological scores"；共定位指数写作 "Mander's Overlap Index"，规范拼法是 Manders'。Figure 7I 的图注把梗死写成 "the infraction of brain tissues"，Figure 3H 的图注写 "Statistical analysis number of ILVs per cell in (G)" 缺谓语。这些都不影响结论方向，但一篇有七张主图、二十余个面板的论文里，拼写与面板指代同时失准，会让读者怀疑图表是在高压进度下拼装的，也增加了复现时对不上号的风险。

### 标题与摘要的断言层级高于结果节的语言

标题是陈述句 "Glycolytic Enzyme HK2 Phosphorylates nSMase1 to Promote Astrocytic Exosomes Biogenesis"，摘要写 "HK2 directly phosphorylates neutral sphingomyelinase 1"，而进入 "HK2 Directly Binds to and Phosphorylates nSMase1" 一节，磷酸化的支撑材料只有 phos-tag 迁移与一张泛磷酸抗体印迹，作者自己也用了 "suggests the possibility for HK2 to phosphorylate nSMase1" 这样的推测句式。标题、摘要与结果节三处的语气依次递减，读者只读标题与摘要时拿到的是已确立的机制，读结果节时拿到的是待验证的假说。规范做法是让三层语气一致：要么补位点证据，要么把标题与摘要降为 "HK2 promotes ... in a manner requiring its kinase activity"。

### 报告规范的完成度：清单缺失，材料信息反而扎实

全文没有声明遵循 ARRIVE，也没有关键实验资源表；但可复现性上有几处做得比同类文献好："Experimental Section" 逐条给了抗体货号与稀释来源（anti-HK2 ab209847、anti-nSMase ab131330、anti-Claudin 5 35-2500 等）、AAV9 三条 shRNA 序列（Y6914、Y6915、Y6916）与立体定位坐标（前囟后 −1.58 mm、旁开 +2.50 mm、深 −0.90 mm）、TTC 与 Bederson 评分均声明盲法。缺口在另一半：16 个糖酵解酶的 siRNA 靶序列未给，qNano 的膜孔径与电压未给，AAV 滴度写作 "106 v.g./mL"，与常规制备滴度相差数个数量级，疑为排版丢失，需核对。

### 补充材料承担了正文没说清的两个关键证据

猴缺氧实验只以 "Figure S2A,B, Supporting Information" 的形式出现，正文用一句 "the number of ILVs within astrocytes in the prefrontal cortex of macaques treated with HH was significantly higher" 带过，既没写在 "Animals" 一节之外的地方交代动物只数，也没说每组几只、缺氧方案的具体气压与时长。单细胞数据部分同样把 Figure S1A–D 全部推给补充材料，正文只保留结论句。对读者而言，这两条证据一个提供了跨物种（非人灵长类）支持，一个提供了"星形胶质细胞来源"的间接依据，都是论证链上的承重点，却在正文里只剩一句判断。规范做法是把只数、方案与量化结果的最小集写进正文或图注，补充材料用于放原始门控、完整聚类图与统计表。

### 伦理与知情同意的表述不完整

"Human Samples" 一节写样本来自中山大学附属第三医院卒中患者与健康志愿者，伦理批准号为 "(2022) 02-015-01"，但全段没有一句涉及知情同意，也没有说明是前瞻采集还是剩余血样回顾使用。动物部分给了 SYSU-IACUC-2020-B0068，食蟹猴部分写批号为 "Number 57 2014"、批准机构为中山医学院伦理委员会，而猴实验在第三军事医学大学完成——跨机构动物实验的伦理归属与运输审批未作说明。作者贡献里写有 "performed funding acquisition"，但全文找不到 Funding 小节，基金资助方与角色因此无从核对。

### 数据可得性只有一句弱承诺

"Data Availability Statement" 全文为 "The data that support the findings of this study are available from the corresponding author upon reasonable request"。对一篇以 Western blot 定量为主要证据的论文，最需要公开的是未裁剪的原始膜图与每一面板的定量表；qNano 的粒径分布原始曲线同样未提供。公共单细胞数据只给了 GSE174574 编号，未给分析代码与参数版本。"Result" 与图注承担了大量数值比较，读者却无法用任何数据集复算其中任何一张图，这是本文可复现性的最大短板。

## 版本与同行评审状态

本文元数据没有 peer_reviewed 记录；所据文本是 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码与期刊页眉页脚，无法从版式判断所见是出版方定稿还是接收稿。正文没有 "Peer review" 一类小节，也没有任何关于开放评审、单盲或评审历史的交代，期刊的同行评审类型无法核实。全文未见预印本、勘误、更正或版本更新的说明；`Conflict of Interest` 仅一句 "The authors declare no conflict of interest"，未涉及评审透明度。资助信息缺失（有 "funding acquisition" 的贡献表述却无 Funding 小节），因此也无法通过基金编号回溯版本记录。

DeepSeek
