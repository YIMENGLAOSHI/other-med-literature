# ORF45 诱导的细丝蛋白 A 磷酸化促进细胞运动与卡波西肉瘤相关疱疹病毒的接触依赖性感染（*PLoS Pathogens*，2025）
证据基础：全文（*PLoS Pathogens*，2025；DOI: 10.1371/journal.ppat.1013737，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注罗列了每个面板的操作，却不给 n、误差棒定义与内参

Fig. 1 的图注是这批图注里最详尽的一个：「A. Ectopic ORF45 WT and F66A, RN or RC mutated constructs were introduced into SLK cells by infection with recombinant lentiviruses. The cells were collected at 72 h post-infection, and whole cell lysates were analyzed by Western Blots as indicated.」它交代了细胞、载体、时间点，却没说每个泳道代表几次独立实验、上样量是否一致、内参是哪一个。

这是全文 Western blot 图注的通病。「as indicated」在 Fig. 1A、1B、1C、1D、1E 中反复出现，把「检测了哪些蛋白、用什么抗体、内参是什么」全部推给读者看条带自行辨认。对于定量结论（例如「ORF45 与 RSK2 WT 或 CA 共表达增强了磷酸化」），没有灰度定量方法、没有内参归一化、没有重复次数，这句话实际上是不可核对的。Fig. 2B 的图注倒是写了「shown as mean ± standard deviation (SD)」，但误差棒的定义只在那一处出现，其余图（Fig. 6、Fig. 7）是否同为 SD、n 是多少，均未交代。

### 全文没有数据可得性声明，而这在发表规范上是硬性缺项

可见文本从「Materials and methods」直接进入「Supporting information」，随后是参考文献。全文没有 Data availability 一节，也没有说明原始 Western blot 膜图、流式原始文件（FCS）、测序或质粒序列的存放位置。

这不是可有可无的礼貌性声明。本文的核心结论建立在大量未量化的 Western blot 与流式百分比之上，而斑图裁剪、曝光饱和、门控策略恰恰是这类数据最容易被无意（或有意）改变的地方。原始膜图与 FCS 文件的公开，是第三方判断「****p < 0.0001」是否可信的唯一途径。同样缺失的还有伦理与生物安全声明：虽然 HUVEC 为商品化细胞、无人类受试者，但 KSHV 属 BSL-2 病原，重组病毒（Bac16、STOP45、ORF45F66A、RN、RC）的操作等级与机构审批在文中一字未提。

### 术语与拼写在关键位置上出错，且错误集中在方法节

「Cell lines, reagents and plasmids」里把 HUVEC 写成「Human umbilical vein epithelial cells」，紧接着又说培养在「complete endothelial cell medium」；同一段里 iSLK 系列细胞被写作「Wild type iSLK.Bac16, ORF45-null iSLK.STOP45 and ORF45 F66A mutated iSLK.ORF45F66A cells」，命名规则前后不统一（有连字符、有点号、有空格）。

时间术语也混用：「starting from the immediately early stage」应为 immediate-early（IE），这是疱疹病毒学的标准分期术语，写成「immediately early」会让检索与引用出现偏差；文中同一处还用了「delayed early stage」，与 IE、early、late 的三分体系并列时缺少界定。蛋白名同样不统一：「Filamin A-S2152A」「Filamin-S2152A」「FLNA S2152A」在正文里交替出现，读者需要自行判断是否指同一个构建。

### 摘要与作者摘要的措辞强度高于结果节能支撑的程度

摘要写「both Filamin A knockout and S2152A knockin abolish this function」「ORF45 deficiency, Filamin A knockout and S2152A knockin dramatically decreases KSHV de novo infection and cell-contact dependent viral infection」。

结果节对应的表述要温和得多：Fig. 6A 是「similarly decreased the percentage of GFP-positive Bac16-infected cells」，Fig. 6B 是「moderately decreased in FilaminA KI cells and dramatically decreased in KO cells」。也就是说，在接触传播这一最关键的表型上，KI 只是「moderately decreased」，而摘要把两者合并为「dramatically decreases」。更值得注意的是，Fig. 6A（游离病毒）里 KI 与 KO 幅度相近，Fig. 6B（接触传播）里 KI 明显弱于 KO——同一对细胞系在两个实验里给出不同幅度的差异，正文对此没有任何一句解释，而摘要取了最强的那一个版本。

### 「invasion」在讨论里出现了两次，但全文没有侵袭实验

讨论的结论段写「These results revealed that ORF45 induces cell detachment, migration and invasion of KSHV-infected cells during lytic replication」，随后又写「ORF45 expression during KSHV primary infection might promote cell migration and invasion」。方法节里的运动相关实验只有两类：Transwell 迁移（8 μm 孔径、fibronectin 包被、20 % FBS 趋化）与划痕愈合。

这两者测的都是二维平面上的迁移，不含基质胶侵袭（invasion）的成分。把 migration 扩写为「migration and invasion」，在肿瘤病毒论文里是一个有实质含义的升级——侵袭意味着细胞外基质降解与基底膜穿透能力，需要完全不同的实验（Matrigel 侵袭小室、明胶酶谱等）。文中既无数据也无方法，这个措辞应当删除或改为「motility」。

### 补充材料承担了几乎所有阴性对照，正文对它们的描述只有一句括注

本文的关键对照分布在 S1 至 S6：S1A–C 是 RSK 抑制剂（BI-D1870、SL0101）对 FLNA 磷酸化的阻断，S2A–C 是抑制剂对迁移与划痕的影响，S3 是 KO/KI 细胞系的构建验证，S4A–B 是裂解复制与产毒的阴性结果，S5 是供体侧 FLNA 状态不影响受体感染，S6 是 BCBL1/BC1 不表达 FLNA。

这六组图承担了「通路特异性」「细胞系真实性」「机制作用点」三类最关键的排除性论证，而正文对它们的引用形式几乎全是「(S1A Fig)」「(S4B Fig)」这样的括注，没有任何一句描述其设计或结果幅度。对读者而言，正文章节读起来像一条没有阻力的直线，而所有可能让它弯折的证据都被折叠进了附件。合理的做法至少是在正文里用一句话说明每组补充图排除了哪一种替代解释。

### 无法核实（需补充材料）

Data availability 声明与原始膜图、FCS 文件的存放位置；KSHV 重组病毒的生物安全审批与操作等级；各图 n 与误差棒定义；Western blot 内参与灰度定量方法；抗体货号、稀释比与 RRID；FLNA KO 细胞回补实验；S2152D 模拟突变；供体共培养的细胞数校准方式；RC/RN 病毒的感染性滴度；补充图 S1–S6 的完整图注与数值。以上信息在正文与可见补充材料中均未给出，本批判无法核实。

## 版本与同行评审状态

本文所据为 *PLoS Pathogens* 2025 年发表版本（DOI: 10.1371/journal.ppat.1013737），文本结构包含 Author summary、Results、Discussion、Materials and methods 与 Supporting information，但未见 Data availability、Ethics statement 与 Funding 各节，也未标注收稿、接收或修回日期。*PLoS Pathogens* 采用匿名评审并公开部分评审历史，但本文件未包含审稿意见或作者回复的链接，故无法判断上述统计与归因问题是否在评审中被提出。全文未提及预印本、勘误或版本更新。文本中保留了「Human umbilical vein epithelial cells」「immediately early」等错误，提示这份 HTML 未经出版方逐句校对，纸本是否一致无法核实。因此本批判的结论仅针对这一份文本。
DeepSeek
