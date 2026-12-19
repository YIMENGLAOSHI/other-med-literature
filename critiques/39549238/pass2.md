# 人类植入前上胚层干细胞与 8 细胞期类胚胎细胞的诱导方案（*STAR protocols*，2024）
证据基础：全文（*STAR protocols*，2024；DOI: 10.1016/j.xpro.2024.103446，PMC 正文 HTML）

## 第二遍：关键试剂、判读标准与推理链

### reporter 的"特异性"全部依赖本文没有展示的实验

"Before you begin" 一节写 "we tested our LEUTX reporter in early human embryos, hESCs as well as somatic cells, showing its specificity for marking 8C blastomeres"。这句话承担了整篇方案的分量：8CLC 的定义、分离、富集、传代维持，全部以"GFP 亮即 8C"为前提。但这句话在本文里没有任何数据、任何图、任何方法细节——没有说明用了多少枚胚胎、处于哪个发育阶段、由哪个伦理委员会批准、GFP 是显微注射质粒还是整合细胞系。更关键的是，在人类胚胎上测试报告基因属于需要专门审批的研究，而全文找不到一句机构伦理批件或胚胎使用许可的表述，文末只有出版社模板句 "Undertaking any experimental protocol requires adherence to local institutional guidelines"。于是本文最核心的一句特异性声明，既不可查证，也没有伦理落点。

### 报告基因的构造本身缺阴性对照

"Generation of 8C::GFP reporter" 段的做法是：以 prEpiSC cDNA 为模板扩增 LEUTX 转录起始位点区，片段 "should be 2231 bp"，用 SpeI-HF 与 MluI-HF 切 pT2-CAG-GFP "to remove CAG promoter"，再把人源 2.2 kb 片段连入。这里有两个设计问题没有被处理。第一，去掉 CAG 后，驱动 GFP 的只剩这 2.2 kb 基因组片段，文中没有说明它是否包含可独立起效的启动子元件，也没有加最小启动子；一个 2.2 kb 片段直接连 GFP 在很多位点会因整合位置效应而沉默或异位激活，而方案对此没有任何位点或拷贝数控制。第二，也是最要紧的，全文没有阴性对照构建——没有"无启动子 GFP"、没有"随机基因组片段驱动 GFP"、没有"LEUTX 编码区而非 TSS 驱动 GFP"。缺这三种对照，就无法排除"亮细胞"是整合位点造成的，而不是 LEUTX 位点活性造成的。文中能提供的验证只有 "Sequence and examine these colonies for correct LEUTX::GFP insertion"，即测序确认连对了，这与"报告基因特异"是两件事。

### "80 代无核型异常"没有任何数据，且被"most of"自我削弱

"Before you begin" 里有一句很强的话："No karyotype aberration was observed in most of prEpiSCs even after 80 passages, while other naive hPSCs usually exhibited quite abnormal karyotypes after 10 to 12 passages." 这句话是对全文方法学价值的核心辩护——它把 prEpiSC 与 5iLA、PXGL、t2iLGö 等体系区分开来。但文中没有核型数据：没有 G 带图，没有 CNV-seq，没有检测了多少株、每株多少个中期分裂相、由谁判读。更麻烦的是 "most of" 这个限定词——它直接承认有一部分 prEpiSC 出现了核型异常，却没有说明比例。一句"多数没有异常"在方法学论文里等于"部分有异常"，而后半句对他体系的评价（"10 to 12 passages"）也没有给文献出处或本文自己的对照实验。这类比较若成立，是全篇最有价值的信息；若不成立，就是最容易被引用错的一句。

### 分选门控与去饲养层的判据都不可复现

"Prepare cells for FACS sorting" 一段的操作是完整的：Accutase 消化 3 分钟、PBS 加 0.1% BSA 重悬、40 μm 滤网过滤、加 5 μg/mL Plasmocin。但判据缺失："Sorting the GFP+ cells using flow cytometer" 没有给门控图，没有荧光减一对照（FMO）或未转染 prEpiSC 作背景，摘要式的 "with strong signal" 无法转成电压与阈值。分选后也没有回测纯度——没有把分选出的细胞重上一遍流式报告阳性率。到 "Generation of blastoids from ci8CLCs" 一步，问题更明显："Resuspend the ci8CLCs in PBS with 0.1% BSA and sorting out feeder cells according to the size of cells"。用前向/侧向散射按大小剔除饲养层，前提是饲养层与 ci8CLC 在散射图上可分；丝裂霉素处理的 MEF 与人类胚胎干细胞系在尺寸上高度重叠，尤其 ci8CLC 是 "dome-shaped" 聚集体消化后的细胞。文中没有给这两个群的散射边界。若饲养层未被剔除干净，后续 "blastoid" 就是人鼠混合聚集体，而 Figure 4C–4E 的免疫染色并未标注物种特异性二抗是否经过鼠组织吸附。

### 定义"8C 身份"的核心抗体不在资源表里

正文写 "The protein level of LEUTX increased dramatically in ci8CLC (Figure 3B)"，对应图注是 "Immunofluorescence analysis of 8C-specific transcription factors LEUTX and pluripotent markers SOX2 in prEpiSCs and isolated ci8CLC"。然而 "Key resources table" 的抗体栏只有七种：Anti-SOX2、Anti-OCT4、Anti-GATA3、Anti-NR2F2、Anti-SOX17、Anti-SSEA4、Anti-TFCP2L1。没有 anti-LEUTX，也没有 anti-DUX4、anti-ZSCAN4、anti-TRIM43B。也就是说，全文唯一一张直接显示"8C 蛋白在 ci8CLC 中升高"的图，所用一抗不在资源表中：没有货号、没有稀释比、没有 RRID。第三方据此无法复现 Figure 3B，也无法判断该抗体是否经过敲低或过表达验证。对一份 protocol 而言，资源表就是它的可执行性，缺一味关键抗体等于缺一步。

### 长期维持的证据来自另一个报告基因构建

"Expected outcomes" 里有一句括号式的交代："In Figure 5 we have used the cells which contain LEUTX-mCherry reporter from our related article, so the 8CLC was indicated by mCherry+ cells." 而 Figure 5B 图注写 "FACS analysis shows mCherry positive cells in passage1 and 2 of ci8CLC"。全篇其余部分一律用 8C::GFP。这意味着"ci8CLC 可传 2–3 代、LEUTX 阳性细胞得以维持"这一唯一支持长期培养的证据，来自另一种荧光蛋白、另一个载体、可能另一株细胞。GFP 与 mCherry 的成熟时间、毒性、被流式检测的灵敏度都不同，两份构建的整合拷贝数与位点也不会相同；用一个报告基因体系的传代曲线去支撑另一个体系的稳定性，属于跨体系外推。作者在同一段还写 "The ci8CLC can be passaged for 2–3 times"，而 Figure 5 只显示 passage1 与 passage2，第三代没有图。

### 从"能形成 blastoid"到"全能性"这一步跨得太远

正文写 "Totipotency (Cell characteristics of ci8CLCs) is assessed by multimodal analysis involving RT-qPCR (Figure 3D) of specific markers and blastoid formation assay (Figures 4B–4E)"。把"聚集成类囊胚结构"直接读作"全能性"，推理上有两处缺口。其一，全能性的操作定义是能产生胚胎内、胚胎外全部谱系并支持完整发育，blastoid 只证明了细胞能在 AggreWell 400 微孔里自组织出腔、ICM 与 TE 样层，没有移植实验，没有体内发育证据，也没有四倍体补偿这类在金标准上才用的检验。其二，判读标准是主观筛选："Select well-formed blastoids (which forms a cyst cavity with TE and ICM)"，由操作者在"体视显微镜下"挑，没有评分表、没有双人独立盲评、没有与真实人类囊胚的同尺度形态学比对。标记组合为 SOX2/GATA3、SOX2/NR2F2、SOX17/OCT4/GATA3 三组，只能区分 ICM、泛 TE 与原始内胚层，不足以证明 polar TE 与 mural TE 的真实分化。产率 "about 70%" 也就失去了分母意义——"well-formed" 由谁定，70% 就是谁的 70%。

### ZSCAN4 的归因假设与本文自己的观察相互拆台

"Limitations" 一节写 "we do not know why ZSCAN4 is activated in prEpiSCs... We speculate that ZSCAN4 activation may be associated with DZNep treatment during prEpiSC induction. DZNep can reduce H3K27me3 in stem cells." 这个假设有一个直接的内部矛盾：DZNep 只在 prEpiSC 诱导培养基里出现（0.05 μM），维持用的 GIX 培养基不含 DZNep；而作者又说 "prEpiSCs expressed the 8C-specific ZGA genes robustly, such as ZSCAN4"——稳定 prEpiSC 在无 DZNep 的 GIX 中长期培养仍高表达 ZSCAN4。若 ZSCAN4 由 DZNep 的 H3K27me3 降低所致，撤药后应当回落；若撤药后仍高，则 DZNep 不是原因。文中没有做撤药时间序列，也没有 ChIP 或 H3K27me3 水平测定，假设与观察并列写在同一段却未被彼此检验。这不是措辞问题，而是"prEpiSC 究竟是 8C 前态，还是药物造成的表达假象"这一根本问题的悬置。

### 无法核实（需补充材料）

LEUTX 报告基因在人类胚胎、hESC、体细胞中的特异性验证数据与伦理批件号；报告基因的整合位点、拷贝数与阴性对照构建；prEpiSC 的核型检测方法与"most of"对应的比例；FACS 门控策略、FMO 对照与分选后纯度回测；去饲养层所依据的散射边界；anti-LEUTX 等一抗的货号与验证方式；Figure 5 所用 mCherry 构建与细胞系来源；blastoid 的评分标准与"well-formed"的判定者；DZNep 撤药实验——正文、资源表与可见图注均未提供，本批判无法核实。

DeepSeek
