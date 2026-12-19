# 升高的 CD36 通过激活 Hippo-YAP 介导的失巢凋亡抵抗驱动乳腺癌淋巴结转移（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-09346-4，PMC 正文 HTML）

## 第二遍：证据强度、偏倚与结论边界

### "脂质富集的淋巴微环境"这一前提，实测证据来自大鼠肠系膜淋巴

全文的立论前提写在摘要第一句之后："Given the lipid-enriched lymphatic microenvironment, we identify the fatty acid transporter cluster of differentiation 36 (CD36) via TCGA-based screening"。支撑这个前提的实测数据在 Fig. S1E–G，Methods 的 "Cannulation of lymph duct in rat" 一节写明做法是"the mesenteric lymph duct"插管，取 SD 大鼠的肠淋巴，再用 "Triglyceride Assay Kit (ETGA-200) and free Fatty Acid detection kit (EFFA-100)" 测 TG 与 FFA。

肠系膜淋巴之所以富含脂质，是因为它直接收集小肠吸收的乳糜微粒，这是消化道生理的必然结果，与乳腺的淋巴引流没有可比性。乳腺的淋巴液来自腺体间质液，其脂质含量、乳糜微粒比例与肠淋巴不在一个量级。用一个已知会因进食而剧烈波动的肠淋巴模型，来论证乳腺癌细胞在腋窝淋巴结途中面对的是"脂质富集"环境，是把两个解剖部位的性质混为一谈。而这个前提一旦松动，"CD36 作为脂肪酸转运体在淋巴中提供生存优势"的整个选择压力就失去了场景基础。

同一处还有跨物种问题：SD 大鼠的肠淋巴被直接加到人乳腺癌细胞上（Fig. 3A），没有任何稀释、成分表征或批次一致性说明。若这批淋巴的 FFA 浓度远高于人乳腺间质液，那么"T-47D 在淋巴中维持膜电位、MDA-MB-231 崩解"这一组结果，测的可能是两株细胞对极端脂毒性的耐受差异，而非生理性的失巢凋亡抵抗。

### 体内终点无法把"活着到达"与"到达后长起来"分开

所有在体实验的读数只有三类：IVIS 生物发光（Fig. 2A、2F、2K；Fig. 6C）、淋巴结体积与重量（Fig. 2C、2H、2M；Fig. 6B）、GFP 免疫荧光计数（Fig. 2D、2I、2N）。这三类都反映"最后驻留在淋巴结里的肿瘤细胞总量"，而本文要证明的是"细胞在淋巴转运途中抵抗了失巢凋亡"。

这是两个不同的事件。淋巴结变大、发光更强，既可能因为更多细胞活着到达，也可能因为到达的细胞增殖更快、或原发灶释放的细胞更多。要区分，需要在注射后的早期时间窗（数小时到数天）做循环肿瘤细胞计数、或在引流淋巴结做早期凋亡标志（cleaved caspase-3）的时间序列，也可以在淋巴结内直接做 Annexin V 染色。本文一项都没做，而"anoikis resistance"这个词在标题、摘要与结论里各出现一次。

与之配套的一个缺口是原发灶。Methods 写 "Twenty-eight days after the tumors in the foot-pads reached a volume of ~100 mm3"，这说明作者控制了取材时点，但 Fig. 2 的图注只给出淋巴结体积的组间比较，没有给出两组原发灶体积或重量的统计结果。若 231-CD36 的原发灶本身更大，转移到淋巴结的细胞基数就更多，淋巴结的差异可以在完全没有任何"抗失巢凋亡"机制的情况下出现。

### CD36 与"转移能力"的关联在作者自己的数据里是反向的

Fig. S2A 与 Fig. S2D 显示，CD36 在管腔型细胞系（T-47D）中高、在三阴性细胞系（MDA-MB-231）中低——MDA-MB-231 恰恰是乳腺癌研究里最经典的转移模型。而 Fig. 2 的核心比较正是"CD36 缺失的 231 过表达 CD36 后转移到腘窝淋巴结的能力增强"。也就是说，本文要证明 CD36 驱动转移，用的却是一株本来就能转移、只是 CD36 低的细胞。

作者的应对是在讨论里引入一个事后解释："we considered that some TNBC rely on aerobic glycolysis, namely the 'Warburg effect', and are inclined to hematogenous metastasis, rather than relying on lipid metabolism to drive LNM"。这个解释本身不荒谬，但它是为了调和"TNBC 转移能力强而 CD36 低"这一矛盾而构造的，没有任何实验检验——没有做 TNBC 细胞的血行转移与淋巴转移的配对比较，也没有测两组细胞在淋巴液中的糖酵解通量。一个能够在数据出现后任意调节的解释框架，不能算机制证据。

### PPARα-CYP7A1-胆汁酸这一段，缺了三个关键测量

这一段链条是：CD36 促进脂肪酸摄取 → 激活 PPARα → 上调 CYP7A1 与 HMGCR → 胆汁酸与胆固醇升高 → 抑制 YAP 的 S127 磷酸化与泛素化降解 → YAP 核转位。支撑它的证据是蛋白水平的 western（Fig. 8C–E）、肿瘤组织生化分析仪测的总胆汁酸与胆固醇（Fig. 8B）、GSEA 相关性（Fig. 8A、Fig. S8F、S8G）与两个药理学工具（GW6471 25 µM、奥贝胆酸）。

缺的第一样是酶活。CYP7A1 是胆固醇 7α-羟化酶，是胆汁酸合成的限速酶，其在肝外组织（尤其乳腺癌细胞）中的表达与功能本身就需要验证。本文只给了蛋白条带，没有测 7α-羟基胆固醇（CYP7A1 的直接产物）、没有测酶活性、没有做同位素或荧光底物转化实验。"CYP7A1 表达升高"与"胆汁酸合成增加"之间，隔着一步没有被测量的催化活性。

缺的第二样是胆汁酸谱。Fig. 8B 用 "Hitachi Biochemical Analyzer" 测 "total bile acid (TBA)"，这是临床生化里测血清总胆酸的比色法，给出的是一锅总量。胆酸、鹅去氧胆酸、脱氧胆酸、石胆酸对 YAP 的作用并不相同，本文却把"胆汁酸升高"当作一个均质的量处理。更实际的问题是，肿瘤组织匀浆里的 TBA 无法排除血液污染，而血清胆酸与组织内胆酸是完全不同的池。

缺的第三样是药理工具的特异性说明。GW6471 是 PPARα 拮抗剂，奥贝胆酸是 FXR 激动剂——而 FXR 激活的经典后果正是抑制 CYP7A1 转录。用奥贝胆酸去"减弱 CD36 诱导的 YAP 核转位"，结果方向可以与"降低胆汁酸"一致，但奥贝胆酸本身是胆汁酸衍生物，也能直接作用于其他受体，用它来支持"胆汁酸→YAP"这条通路，等于用一个作用于同一通路的分子去证明这条通路存在。讨论里也没有处理这个循环。

### YAP 的"激活"被写成了磷酸化降低，但比值才是判据

Fig. 5E 显示 CD36 过表达后总 YAP 蛋白升高，Fig. 5F 显示 YAP1 mRNA 不变，Fig. 5G 显示 p-YAP(S127) 降低。这三条合起来支持的是"CD36 通过翻译后机制增加 YAP 蛋白稳定性"，而 Methods 里的 CHX 追踪与 MG132 逆转（Fig. S5E）正是为此设计，逻辑自洽。

问题在于，p-YAP(S127) 的绝对水平下降，在总 YAP 大幅上升的背景下并不必然意味着磷酸化比例下降——如果总 YAP 翻倍而 p-YAP 只降三成，实际处于磷酸化状态的 YAP 份额是上升的。判定 Hippo 通路是否被抑制，标准做法是报告 p-YAP/YAP 比值，本文没有给。同样，YAP 的"核转位"只有免疫荧光（Fig. 5H、5I；Fig. 8G），给的是核内荧光强度与核质比的半定量统计，没有核质分离 western 的定量，而后者才是这个领域里更常被接受的读数。功能层面的 YAP 活性读数（CTGF、CYR61 等经典靶基因）在抗体表里出现（CTGF, ab6992），正文却没有报告 CD36 对其表达的影响。

### Bcl-2 的直接调控：ChIP 用了 PCR，报告基因换了细胞系

Fig. 7 是全文机制的高潮：JASPAR 预测 TEADs 结合位点，BCL2 启动子 −2100 到 0 全长报告基因，−695 到 −296 的 PS 片段，−433 到 −421 的突变体，ChIP 验证结合。设计是完整的，问题在执行层面。

ChIP 的读出是 "ChIP DNA enrichment was evaluated by PCR"（Fig. 7H），而不是实时定量 PCR，只有一张三组柱状图的 "Statistical analysis of Chip assays"（Fig. 7I）。半定量 PCR 的线性范围窄，无法给出富集倍数，也无法排除引物二聚体与平台期饱和。报告基因实验在 MCF-7 里做（图注 "MCF-7 cells were transfected with YAP1-overexpressing plasmid"），而 ChIP 在 T-47D 里做（Methods: "2 × 10⁶ T-47D cells"）。两套实验用了两株 CD36 状态与亚型都不同的细胞，却共同支撑"YAP-TEADs 直接结合 BCL2 启动子"这一个结论。

更值得追一句的是新颖性声明。Fig. 7 所在小节写 "However, the direct transcriptional regulation of Bcl-2 by YAP has not been reported"，讨论里同一位作者又写 "In addition, the expression of Bcl-2 and Mcl-1 are promoted by the activation of YAP when melanoma cells detached from ECM and acquire anoikis resistance"。前一处在否认既往报道，后一处在引用既往报道，两句之间没有区分"促进表达"与"直接结合启动子"。若要把新颖性限定在"直接结合"，就需要在同一句里说清既往研究做到了哪一步、本文补上了哪一步。

### 人源相关性、细胞机制与动物表型三者之间没有共同的样本

全文的三层证据用的是三批完全不同的材料：157 例组织芯片只测了 CD36 与 YAP 两个蛋白（Fig. 1、Fig. 5B），PPARα 与 CYP7A1 只在细胞系与异种移植瘤里测（Fig. 8C–E），胆汁酸只在足垫瘤匀浆里测（Fig. 8B）。没有任何一例人体标本被检测 CYP7A1 或胆汁酸，也没有任何动物实验测过 YAP 的核质比与 BCL2 启动子占据。

因此"CD36-PPARα-CYP7A1-YAP"这条被写进摘要的轴，实际上是由三段各自独立的证据拼起来的：人体里看到 CD36 与 YAP 相关，细胞里看到 CD36 改变 CYP7A1 与 YAP 稳定性，鼠瘤里看到胆汁酸升高。三段之间靠推论连接。这在机制研究里是常态，但当作者把它写成 "reveal a CD36-PPARα-CYP7A1-YAP regulatory axis" 并列进摘要时，读者会以为这条轴在同一个体系里被完整走通过一次。事实上没有。

### 外推边界与模型选择

在体实验用了两套模型：裸鼠（BALB/c, nu/nu）足垫注射人细胞系（MDA-MB-231、T-47D），以及 BALB/c 小鼠乳腺脂肪垫注射 4T1。前者的 T 细胞缺陷会系统性改变淋巴结的免疫微环境——而淋巴结恰恰是本文的靶器官，NK 与 T 细胞在淋巴结内对肿瘤细胞的清除是转移效率的主要决定因素之一；在一只没有 T 细胞的鼠里观察"细胞能否在淋巴中存活"，结论不能直接搬到免疫健全的人。后者用了免疫健全的 BALB/c 与同系 4T1，这是更合适的模型，却只在 Fig. 2K–O 出现一次，且 Fig. 6 的回补实验又回到裸鼠、每组 4 只。

结论段的措辞是 "may provide therapeutic windows for preventing or reducing metastasis in BC"。这句留有余地，可以接受；但摘要的 "we identify CD36 as a critical regulator of LNM in BC" 用了 "critical"，对应的是裸鼠足垫模型加一组 4 只的回补实验，强度与形容词不匹配。

DeepSeek
