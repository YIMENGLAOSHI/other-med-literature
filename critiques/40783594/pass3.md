# 高尿酸经结合 MLCK 并抑制其泛素化降解诱发大鼠勃起功能障碍（*Communications Biology*，2025）
证据基础：全文（*Communications Biology*，2025；DOI: 10.1038/s42003-025-08607-6，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 年龄区间在三处写法不同

题目、摘要与正文各写一种年龄口径：摘要作"young patients (24–49 years)"，正文临床开头作"patients (20–49 years old) at the physical examination center of SYSU third hospital"，`Participations` 一节又回到"Males aged 24–49 years old"。Study III 的人群被描述为"male patients (20–49 years old)"。下限 20 与 24 的差别看似不大，但它决定了"young"这个词的边界，也决定了 `Fig. 1D` 的 OR 对应的暴露窗口。同一篇论文对同一个纳入标准给出三个数字，读者无法判断哪一个是真正执行的那条。

### 图号与面板号错位，交叉引用指向别处

讨论讲 ML-7 体内实验时写"we used MLCK inhibitor ML-7 in vivo, and we found that ML-7 improved erectile dysfunction in hyperuricemia (Fig. 6)"，而 ML-7 的体内结果在 `Fig. 7`（`Fig. 6` 是 NEDD4L 与泛素化）。讨论另一处写"Masson staining revealed structural damage at 43 weeks, with loss of muscle fiber (Fig. S7)"，正文对应位置却写"(Fig. S3)"。`Fig. 6C` 的图注写"The dot plot of MLCK protein levels in CCSMC analyzed by the two-tailed unpaired t-test from (M)"，而 `Fig. 6` 只有 A–I 九个面板，不存在 M。三处错位分属正文、图注与补充图，说明校样阶段未做逐条交叉核对。

### 图注承担了超出图面的断言，且物种写错

`Fig. 7A` 图注末句写"The oblique lines match the same mouse at baseline and after treatment"，全文动物是大鼠（Uox-KO SD/Wistar 大鼠），"mouse"是从别处模板残留的。`Fig. 1` 图注把统计方法写全了（"The two-tailed unpaired t-test was used in (A–C)"），`Fig. 3F–I` 也标了 n = 3 independent biological replicates，但 `Fig. 5`、`Fig. 6` 的多数面板只给"n = 3 independent biological replicates"而不写检验方法与误差棒定义。CTSA 的熔解曲线（`Fig. 5B, F, H`）是全篇最关键的一张图，图注没有说明曲线拟合方式与 50% 熔解温度的取法，读者无法复原 49 °C 与 52 °C 这两个数。

### 单位与术语的混用

血尿酸在正文里同时用"μmol/L"（引言"serum uric UA measures up to 420 μmol/L"）与"μM"（"455.8 μM""416.1 μM"），两者数值等价但在一篇论文里不应混排。`Fig. 7A` 图注的"ML-7, 10 μM. 3170, 1 μM."与 `Drugs and inhibitors` 的"50 μM 3170"是量级冲突，不只是单位问题。引言把 ED 定义为"the impotence to get and keep an erection firm enough for sex"，把 impotence 与 erectile dysfunction 当同义词使用，术语上不严谨。摘要与讨论反复用"UA enters corpus cavernosum smooth muscle cells"，但细胞内尿酸浓度只在 `Fig. S5E, F` 用 3170 间接反映，从未直接测定。

### 报告规范与伦理批号的覆盖范围

全文没有声明遵循 ARRIVE 或 STROBE，也没有附清单。伦理部分给了两个编号：人体"ZSSOM-Medical Ethics-2020-037"、动物"SYSU-IACUC-2020-B0041"，两者都属中山大学系统。但 Study III 的人群来自"the metabolism department of Shanghai 10th Hospital"，跨中心采集的数据由单一机构的伦理委员会批准，正文未说明上海第十人民医院是否另行审批或是否有互认文件。`Study design` 写"All participants signed informed consent"，却没有说明体检中心那部分人是为科研采血还是复用体检留样。`Animals` 一节只说"All animals were raised in an SPF environment"，未交代 humane endpoint、淘汰标准与麻醉过量以外的安乐死方式。

### 摘要的"三倍"与正文的分母不是同一个量

摘要写"clinical data ... reveal an over 2.5-fold increased erectile dysfunction risk with elevated serum uric acid"，这个 2.5 来自 `Fig. 1D` 的每 100 μM OR；而结果小节标题写"Hyperuricemia increases the incidence of ED by three folds in young patients"，三倍来自 `Fig. 1F` 的卡方检验（"the incidence of ED increased significantly by approximately three folds"）。一个是以 100 μM 为单位的比值比，一个是以高尿酸分组为单位的患病率之比，两者在摘要里共用一个"fold"字，读者很容易把 2.5 与 3 当成同一估计的两个版本。更麻烦的是 `Fig. 1F` 的卡方只给星号与 P 值档位，没有给各组的 ED 例数与率，摘要也没写 Study III 的样本量（对照 21、轻度 20、中度 23、重度 20）。摘要以一个未标分母的倍数收束全部人群证据，这在 ED 这种以问卷自评为主的结局上尤其容易误导。

### 讨论里的"首次"与未经引证的因果措辞

讨论开头用"Herein, younger and non-diabetic participants were enrolled to demonstrate that hyperuricemia was an independent risk factor"，紧接"Our clinical data highlight that hyperuricemia correlated with ED directly because the risk factors mentioned above were excluded strictly"。前半句是 demonstrate，后半句退到 correlated，同一段里两种强度并存。摘要末句"provides evidence for hyperuricemia or gout patients to control uric acid levels and prevent erectile dysfunction"把"控制尿酸可预防 ED"写成已有证据，而全文唯一的干预数据是 16 至 20 周龄大鼠的四个给药组。讨论中还有一处把 ML-7 的临床定位写成"For ED patients with concurrent hyperuricemia and hypertension—a subgroup often refractory to PDE5 inhibitors—ML-7's ability to ameliorate HUA-driven cavernosal hypercontractility without exacerbating hypotension may offer a clinically advantageous niche"，这句里的"often refractory"没有引文，`Fig. S8` 的 MAP 数据也只是单次测量。

### 数据可得性有实质内容，但临床数据缺席

`## Data availability` 一节写得比同类论文具体：主图源数据在"Supplementary Data file"，未裁剪的原始印迹在"Supplementary information"，质粒存 Addgene（ID: 241991 ~ 241993），另有"Additional information is available from the corresponding author upon reasonable request"。抗体与试剂清单在 `Table S7–S8`，引物在 `Table S9`，SPR 仪器型号（Biacore T100、CM7 芯片）与流速（30 μl min–1）都给了，这些是可复现性的加分项。缺口在于三项临床研究的个体数据、IIEF-5 原始评分与 Logistic 模型的完整输出均未公开，`Table S1–S5` 只是汇总表；外部研究者无法重算 OR。

## 版本与同行评审状态

本文文本取自 PMC 正文 HTML，没有页码、没有期刊页眉页脚，因此无法从版式判断它是出版方定稿还是接收稿的排版结果。`## Peer review` 一节留有"Communications Biology thanks the anonymous reviewers for their contribution to the peer review of this work. Primary Handling Editor: Dario Ummarino."，可以确认稿件经过外部匿名评审并有一名处理编辑，但评审是单盲、双盲还是开放评审，正文没有交代。正文未见预印本、勘误（correction）或版本更新的声明，`## Competing interests` 为" The authors declare no competing interests."。元数据中没有 peer_reviewed 记录，故本批判只能依据上述一段评审致谢确认"已评审"，评审报告是否随文公开无法核实。

DeepSeek
