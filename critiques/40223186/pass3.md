# CXCR4 在促进埃博拉病毒入胞与靶向过量糖蛋白经网状噬降解以提升病毒适应性中的双重作用（*Autophagy*，2025）
证据基础：全文（*Autophagy*，2025；DOI: 10.1080/15548627.2025.2492877，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 图注把面板号指错了两次，读者会读成另一组实验

Fig. 2 的图注写到中和抗体时是：「(N) and (O) HEK 293T cells (J) and HeLa cells (K) were pretreated with 15 μg/mL 12G5 and were infected with EBOV trVLPs (106 copies/mL) for 2 h at 4°C」。括号里的 (J) 与 (K) 是上一组 motixafortide 实验的面板号，被原样复制进来，读者无法确定 12G5 实验究竟对应哪两个面板。同一图注还有一处细胞类型错位：「(H) CXCR4 KO HeLa cells and control cells were infected ... at 4°C for attachment detection」之后紧接「(I) CXCR4 KO HEK 293T cells and control cells were infected ... at 37°C for entry detection」，而正文对应的句子是「similar phenomenons were also observed in HeLa cells (Figure 2H for attachment, 2I for entry)」。图注说 (I) 是 293T，正文说 (I) 是 HeLa。这类错位在结果节尤其致命，因为入胞实验的全部说服力就来自「两种细胞都成立」这一点。

### 滴度与浓度在排版中丢了指数，全篇无法还原

方法节写「infected by EBOV trVLPs (1 × 10⁶ copies/mL)」，所有图注则统一写成「EBOV trVLPs (106 copies/mL)」，指数被压成了普通数字。同理，方法节写「1 × 10⁶ cells」，图注与正文中多处出现「106」。这种情况在 HTML 抽取中常见，但后果不只是美观：读者若按图注复算感染复数（MOI），得到的将是 106 copies/mL 这一无意义数值。方法节的转染用量「4 μg plasmids」与「2 μg flag-tagged GP」也同样只有量级而无每孔细胞数与之对应。凡是依赖滴度的比较（附着率、入胞率），都必须有可还原的滴度单位与感染复数，本文这两者都缺。

### 关键方法以「as previously described」带过，且未给可追溯的引用

「Evaluation of viral attachment and entry」一节的起点是「Protocols used for evaluation of viral attachment and entry were as previously described」；「Construction of CRISPR-Cas9 knockout (KO) cell lines」一节同样写「which was described previously」；「Production of EBOV trVLPs and infection」写「Production of EBOV trVLPs were described previously」。三处关键流程都以「此前描述过」替代具体步骤，而正文中没有紧跟文献编号可对应（本批判所见文本在方法节内未出现指向具体文献的编号）。对一篇所有结论都依赖 trVLP 体系的研究，trVLP 的生产参数（质粒比例、收毒时间、浓缩方式、冻融次数）就是可复现性的核心，把它们交给「previously」等于把复现责任转嫁给读者。

### 数据可得性声明与数据量不匹配

「Data availability statement」写「All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials. The GP-interacted proteins were listed and uploaded as a single Excel file. Additional data related to this paper are available on reasonable request」。问题在于本研究的核心证据大量是图像而非数值：Western blot 的原始膜、共聚焦的原始 z-stack、LC-MS/MS 的原始谱图与蛋白鉴定表（1781 与 1073 个蛋白）、以及十株敲除细胞系的测序峰图，都不在「paper and/or Supplementary Materials」里。「on reasonable request」在当前的报告规范下已不被视为可复现的数据共享方式，尤其当结论依赖灰度定量时。

### 没有任何生物安全与机构审批的交代

本文涉及埃博拉病毒糖蛋白表达质粒与 trVLP 系统的构建与操作，属于需要机构生物安全委员会审批的研究类型。全文从「Cell lines」到「Statistical analysis」，没有出现生物安全等级、机构批准编号或重组 DNA 操作许可；也没有说明 trVLP 是否在 BSL-2 条件下操作、是否有额外的风险评估。同一批文本里，作者对细胞支原体检测（「tested negative for mycoplasma contamination」）与质粒测序（Sanger）倒是有交代，说明作者知道该写什么，缺的是生物安全这一节。对一篇发表于微生物学专业期刊的埃博拉相关论文，这是报告结构上的实质缺口。

### 图注的统一句式掩盖了每个面板不同的比较结构

几乎每张图的图注都以同一句收尾：「Data are presented as means±standard error of measurements (SEMs) of three independent experiments. Two-tailed Student’s t test was used. ****p < 0.0001, NS, non-significant」。但同一张图里并存着两类比较：转染组对空载体（两两），以及浓度梯度或基因型梯度（多组）。以一句「t test was used」覆盖全部面板，读者无法知道 Fig. 1N 的三个剂量之间是否做过两两检验，也无法知道 Fig. 1P 的野生型与 KO 比较是否单独校正。Fig. 2 的图注改写为「one-way ANOVA and post hoc Tukey test for (F) to (O)」，却又把 (B) 到 (E) 留给 t 检验，而 (B) 到 (E) 恰恰是「过表达 vs 野生型」的四个面板，比较结构并不比 (F) 到 (O) 简单。

### 术语与拼写在关键句上不稳定

「CXCR4-mediated」在讨论节被写作「CXCR4-medaited」两次（涉及 glycan cap 与 IFL 两段），「redifferentiation」式的构词错误在本文表现为「autophagosome-lysosome」「reticulophagic」等术语在正文与图注之间不统一；「Statistical analysis」一节写「Statistical analysis was preformed using GraphPad prism 10 software」，拼写错误出现在方法学声明句里。更需要注意的是「KO」与「knockout」的混用：正文有「CXCR4 gene knockout HEK 293T cells」，图注有「CXCR4 KO HEK 293T cells」，而方法节又写「HEK 293T CXCR4 KO, HGS KO, ...」，读者需要自行确认这些是否指同一批单克隆。缩写首次定义在摘要的 Abbreviations 列表中给出，但正文首次出现时未再定义，符合期刊格式，却不利于独立阅读。

### 结果与讨论的时态掩盖了哪些是实测、哪些是设想

讨论节的句子常以「We found that ...」开头，但其中若干条并非本文实测：「We found that CXCR4 interacted with GP on the EBOV particles」——如前所述，实验是细胞裂解液共沉淀；「We found that CXCR4 can increase EBOV replication」——读数是 VP40 蛋白；「We found that knocking out of the key ATG genes ... could alleviate CXCR4-mediated GP degradation」——确实做了，但未量化。把不同强度的证据统一装入「We found」这一句式，读者无法区分哪一条有直接测量、哪一条是从别处借来的推论。讨论末句「our conclusions need further confirmation on authentic virus in our future study」是诚实的，但它出现在全文最后，前面的所有「We found」已经先入为主。

## 版本与同行评审状态

本文所据文本取自 PMC 正文 HTML，无页码与期刊页眉页脚，故无法从版式判断其为出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段，正文亦未说明 *Autophagy* 采用何种评审模式；该刊是否公开评审报告，文本内没有线索。全文未提及预印本、勘误、更正或版本更新，是否存在早期版本无法核实。可以确认的是，文本中保留了 Fig. 2 图注的面板号错位与指数丢失等排版层问题，说明这份 HTML 未经作者校样后的二次整理；至于出版版是否已修正，同样无法核实。

DeepSeek
