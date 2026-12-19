# miR-128-3p 同时过度激活 Wnt/β-catenin 与 TGFβ 信号赋予非小细胞肺癌化疗耐药相关转移（*Nature Communications*，2017）
证据基础：全文（*Nature Communications*，2017；DOI: 10.1038/ncomms15870）

## 第三遍：写作、报告规范与可复现性

### RECIST 的四档定义在方法里被写反了

Methods 的"Tissue specimens"一段给出疗效判定标准，其中 SD 被定义为"at least a 20% increase in the sum of diameters of target lesions and an absolute increase of at least 5 mm in the sum"，这正是 RECIST 1.1 里 PD 的定义；紧接着 PD 被定义为"neither shrunk sufficiently to qualify for PR nor increased sufficiently to qualify for PD"，这又是 SD 的定义。两档互换之后，PR 64、SD 122、PD 22 这三组病例的归属是否也被互换，正文没有澄清。Fig. 1i、1j 的核心比较正是"PR 组 miR-128-3p 低于 SD/PD 组"，判据写反直接威胁这条临床结论的可解释性。

### 人源细胞接种到裸鼠身上，被写作"syngeneic mice"

动物方法段写"re-transplanted into syngeneic mice for receiving the next round of CDDP or control treatment"。同一段的动物是"female BALB/c nude mice"，细胞是 A549-luc 人肺腺癌。人源肿瘤细胞接种于免疫缺陷小鼠不构成同系移植，"syngeneic"在这里是错误的免疫学用语，正确的表述是同种异体/异种移植（xenograft）。这一处不影响实验本身，但它出现在建立整个耐药模型的关键句里，会让读者误以为存在免疫系统完整的同系模型。

### 方法段落之间有一次明显的串行

"RNA extraction and quantitative real-time PCR"一节的前半段讲 miRNA 的提取与 TaqMan 绝对定量，末尾却接上"Total mRNAs were extracted using Trizol (Invitrogen) and their expression levels were normalized to GAPDH and analysed using Gene Expression Assays (Promega)"。miRNA 绝对定量的归一化参照是 U6 与合成寡核苷酸标准曲线，GAPDH 与 mRNA 表达谱属于另一套实验。读者无法判断这句描述的是 Fig. 1f 的样本处理，还是后续某个未标明的 mRNA 定量。

### 数据可得性只有一句话，与方法里的三个 GEO 编号脱节

"Data availability"全文为："The authors declare that the data supporting the findings of this study are available within the article, its Supplementary Information files or from the authors."而 Methods 里其实给了明确的登记号：GSE67729（总）、GSE67727（miRNA 表达谱）、GSE67728（mRNA 表达谱）。两句并列时，前者实际上撤回了后者所提供的可复现性承诺。芯片原始数据是有的，问题在于写作者没有把已有的公开资源写进声明；未裁剪的免疫印迹虽以"Supplementary Fig. 10"承诺，但正文对补充图的编号引用只到 Fig. 9，读者难以确认这一份材料是否随文发布。

### 盲法声明在统计段与动物段互相否定

统计段写"Data analysis was performed by two independent investigators who were blinded to the sample groups"。动物段则写"Bioluminescent imaging of primary tumours and metastases was not performed in a blinded manner"。两句话都出自 Methods，指向同一批体内数据；一句说分析者设盲，一句说成像不设盲。由于体内结论的主要读数就是生物发光强度，读者会以后一句为准，那么前一句的适用范围就应当被限定（例如仅指体外实验与病理判读）。

### 报告规范被笼统引用，却没有落到本文的主要证据类型上

统计段声明"following the REMARK reporting guidelines"。REMARK 是针对肿瘤预后标志物研究的报告清单，适用于 153 例与 234 例两个队列的生存分析；而本文的主要证据是细胞与小鼠层面的机制实验，这部分既没有 ARRIVE 的条目（随机化、盲法、样本量依据、排除标准都缺），也没有在任何地方声明遵循。把一份清单的名字写进方法，会让读者以为全部证据类型都按清单报告过。

### 数据、材料与伦理披露

可核实的披露包括：细胞系经 STR 鉴定并检测支原体（明确写出 IDEXX RADIL 与中山大学法医实验室两处）；未裁剪印迹承诺提供；两套芯片数据有 GEO 编号；患者标本来自中山大学肿瘤防治中心，写明取得知情同意与机构伦理委员会批准；动物实验经中山大学实验动物管理委员会批准。缺口在于：伦理批号与批准日期均未给出；动物实验的随机化仅有一句"each mouse with different weight was randomly allocated"，无分组隐藏与样本量依据；患者队列的随访起止时间、末次随访日期与失访处理未交代。

### 无法核实（需补充材料）

伦理批号与批准日期；153 例与 234 例队列的随访起止与失访处理；PR/SD/PD 三组在定义写反后是否按正确标准归类；"Supplementary Fig. 10"的未裁剪印迹是否随文发布；GEO 三个编号对应的样本数与处理组；极限稀释各剂量点的动物数；"data not shown"涉及的细胞系清单与效应量——以上均无法从所据文本核实。

## 版本与同行评审状态

所据文本为出版方 PDF 形态的全文，文首同时印有"Received 30 Jun 2016 | Accepted 10 May 2017 | Published 19 Jun 2017 | Updated 30 Mar 2018"四个日期，即正式出版约九个月后另有一次更新，但正文未说明更新内容（更正、作者信息或排版）。本库元数据不含 peer_reviewed 字段，也未记录该刊对本文采用的评审类型、审稿报告是否公开，以及是否存在预印本。因此写作层面的判断只能按已发表版本作出，无法与更新前的版本比对。

DeepSeek
