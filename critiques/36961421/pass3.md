# 以卵巢癌细胞对抗胰腺癌（*Aging*，2023）
证据基础：全文（*Aging*，2023；DOI: 10.18632/aging.204608）

## 第三遍：写作、报告规范与可复现性

### 伦理声明的位置与措辞都不对

"AUTHOR CONTRIBUTIONS""CONFLICTS OF INTEREST""Ethical Statement""FUNDING"四段被排在"Supplementary Material"这一标题之下，读者要读到正文结束才看见。伦理声明写"approved by the Animal Care and Use Committee of the Peking University Health Science Center"，没有批准编号；引用的规范写作"NIH publication no.85Y23, revised 1996"，正确写法应为 NIH Publication No. 85-23。缺编号意味着无法核验审批范围与有效期。

### ARRIVE 要素几乎全缺

动物实验只交代了品系（BALB/c nude，雄性，6–8 周，16–20 g）、供应商、SPF 级别与饲养条件。缺的是：随机化（如何把成瘤小鼠分到四组）、盲法（瘤体积由谁测、是否知晓分组）、样本量依据（n=6–7 与 7–8 从何而来）、排除标准（有无小鼠因瘤体过大或溃烂被剔除）、humane endpoint（"When the tumor grows to a certain extent"——多大算"一定程度"）。最后这一条尤其要紧：它是取材时点的定义，现在这个定义无法复现。

### 图注插在正文中间，阅读路径断裂

Results 的每一节都是"正文叙述 + 图注文本 + 图号"，图注（例如"(A) The inhibition of SKOV3 cell on SW1990 cell in vitro. After 11 days of treatment, the mice were euthanized for analysis of tumors..."）被直接嵌进段落。读者在一段论证中间会遇到一段描述性文字，然后再回到论证。这不是排版小节：它使"结果陈述"与"图注事实"混为一体，读者难以判断哪一句是数据、哪一句是解释。

### 术语与命名混乱

"CCC"在摘要里没有定义，到引言最后一段才出现"cancer with cancer (CCC) therapeutics"；此前一律写作"this strategy""the proposed therapeutics"。细胞名称有 SKOV3、SKOV3GFP、SKOV3^TP53+GFP、SKOV3TP53+GFP 四种写法混用，上标丢失。讨论里"we upped the dose and frequency of cell injection"属口语，应改为具体剂量与频次。Fig 1A 图注写"top ten agents with least odds ratio (OR) value"——OR 越小越相关这一读法未在正文解释，而 OR 与 Spearman Rho 同时用于排序，两个指标的取舍标准也没说。

### 数据可得性：一半合格

RNA-seq 存于 GEO GSE212173，并给出分析工具（DESeq2 1.16.1）与阈值（FC≥2 或≤0.5），这一部分可复现。但 DEG 列表之外的六个补充文件（Supplementary Files 1–6）没有 DOI 或存储地址，Fig 3B–3E 的富集结果全部依赖它们；DrugMine 是商业工具（北京 JeaMoon Technology），其算法、参数与"agent"库的构成均未公开，而它正是整篇文章的起点。没有这一步的可复现性，读者无法判断"ovarian serous carcinoma 进入 top10"是稳健结果还是参数产物。

### 报告规范的适用选择

按研究类型，本文应至少并置两套规范：动物实验用 ARRIVE，临床前疗效评估可参照 STAIR 之类的转化研究清单（明确剂量-反应、盲法、样本量、独立重复）。文中两套都没有提及，也没有"Limitations"小节——虽然讨论中散落着两条限制（瘤内注射的临床可行性、只用了两个剂量），但缺一个集中的、逐条对应的方法学局限段落。

### 结构：先有结论，后补数据

引言用四段铺陈胰腺癌治疗现状，第五段直接给出"我们筛选到卵巢浆液性癌，因此卵巢癌细胞可用于治疗胰腺癌"，随后才是实验。也就是说，文章的叙事是"计算发现→立即转为疗法假设→用两组实验确认"，而没有一段讨论"表达谱反相关在什么条件下才可能对应可施加的干预"。这个缺环在写作层面表现为：读者始终不知道作者预期的机制是什么（是分泌因子？是竞争？是诱导分化？），因而也无法评估实验是否在检验它。

### 一处应当保留的诚实

讨论末尾列出"a number of scientific and technical questions need to be further answered"，包括瘤内注射的临床实施、剂量选择、以及是否可推广到胶质母细胞瘤。这段放在"new breakthrough"之后，语气上自相矛盾，但内容是对的：它承认了从裸鼠皮下瘤到临床的距离。引用时应把这段与摘要并读。

## 版本与同行评审状态

本文本取自 PMC 全文 HTML，对应 *Aging*（Albany, NY）2023 年第 15 卷第 6 期（卷期依 Crossref 记录；档案元数据的年份字段为空）。HTML 版含正文、图注、方法与补充材料清单，未见投稿日期、修回轮次或审稿意见，评审历史无法核实。是否为预印本、是否发布过更正（Correction）、 expression of concern 或撤稿声明，无法核实——该刊近年有较大规模的论文完整性问题争议，但本文的具体状态不在本批判可核实范围内。期刊分区与影响因子无法核实。Supplementary Files 1–6 的内容、DrugMine 的算法与 agent 库构成，均无法核实。

DeepSeek
