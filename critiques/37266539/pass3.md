# 创伤应激障碍专题导读（*Frontiers in neuroscience*，2023）
证据基础：全文（*Frontiers in neuroscience*，2023；DOI: 10.3389/fnins.2023.1207953，PMC 正文 HTML）

## 第三遍：写作、报告规范与可复现性

### 参考文献表只剩题名，被评述的六篇文章一篇也没进去

文末的 `## References` 一节列了四条，每条只有一句题名，没有作者、年份、期刊、卷期、页码与 DOI。四条题名分别是成本分析、疫情期间大学生心理症状、卒中后 PTSD 的系统综述与捕食性应激诱导海马细胞凋亡，正好对应正文里被引的四组工作。而被正文重点评述的六篇文章——Wang et al.、Niu et al.、Jiang et al.、Chen et al.、Sarkar et al.、Desnouveaux et al.——一篇都没有出现。

正文的引用方式是"(Bothe et al.,)"这样的括号作者名，括号里留了逗号却没有年份，像是从作者-年格式里删掉了年份却忘了补编号。结果是一种双重失效：没有年份与编号，检索不到；没有进参考文献表，翻不到。对一篇以"导读"为唯一功能的文本，这等于取消了它的功能。

### 成本数字的写法让读者无法判断百分比的分母

开篇的数字串是"~43,000 EUR per individual, which is three times higher than costs for non-exposed controls. Of these costs, 59% are caused by mental disorders, 18% specifically by PTSD"。

"Of these costs"指的是 43,000 这个总额，还是增量成本（与对照组的差额）？两种读法给出的绝对数差三倍。而 18% 是总额的 18%，还是那 59% 里的 18%，同样没有说。若按前者读，PTSD 直接成本约 7,700 欧元；若按后者读，约 4,600 欧元。文中用"~"（波浪号）标注 43,000，又用整数百分比，精度前后不匹配：一个约数被拆成两个精确到个位的比例，读者会误以为分解是精确的。"three times higher"这个说法本身也有歧义（是三倍，还是高出三倍即四倍），英文写作规范里通常要求写成"three times as high"或"four times"。

### 缩写、组名与频段标识的处理不统一

TSDs、PTSD、mPFC、ECoG、SSRI、DRD2/ANKK1、Low θ、β2 这八个术语里，前四个在首次出现时给了全称，后四个没有。SSRI 只在"after SSRI (fluoxetine) treatment"里出现，全称未展开；DRD2/ANKK1 rs1800497 C>T 未说明这两个基因符号是相邻基因还是同一基因的别名，读者若不知道 ANKK1 与 DRD2 的物理位置关系，就看不懂这个位点为什么被这样标注；Low θ 与 β2 没有任何频段边界，而 ECoG 分析的结论完全建立在这两个频段的划分上。

组名同样含糊。"Psycho-therapy group 1 and Control group 1"与后来的"Psycho-therapy group 2 and Control group 2"，用序号区分两个阶段的随机，却没有说明第 1 阶段的干预内容（"preventive intervention for PTSD"具体是什么疗法、几次、由谁实施）与第 2 阶段的"supportive therapy"有何不同。"Psycho-therapy"中间加连字符也不是通行写法。

### 全文没有一张图、一张表

这在导读类文本里是可以避免的浪费。六篇文章的核心参数分散在四段连续文字中：设计（横断面调查、meta 分析、两阶段随机、动物实验）、样本（13.1% 的分母未知、5,515 人、170 例、动物数未知）、主要终点（PTSD 症状、rs1800497 基因型、量表分、少突胶质细胞计数、僵立/回避行为、ECoG 功率）、主要结果（OR = 1.73，95% CI = 1.14–2.62，I2 = 58.9%；16.5%；"fine effect"；三条频段关联）。这些参数本来最适合放进一张四列表，读者一眼就能比较哪几篇是人群研究、哪几篇是动物研究、各自的证据层级差多少。

现在它们被埋在段落里，读者要自己从"A previous study reported that..."这样的从句里把设计要素抠出来。图表的缺席不只是排版问题，它掩盖了一个事实：六篇文章的证据等级差距很大，而连续行文让这种差距变得不可见。

### 报告规范：社论不适用清单，但"编辑角色"应当交代

社论不适用 CONSORT、STROBE、PRISMA 这类清单，这一点没有争议。但 Frontiers 的 Research Topic 社论有两项是可以交代而本文没交代的：一是专题的收稿与取舍标准（六篇是投稿全貌还是筛选后的结果），二是编辑在其中的角色（是否处理过其中某篇的审稿、是否与被评述作者有合作关系）。

`Conflict of interest` 只有一句标准声明："The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest."。这句只覆盖商业性利益，不覆盖学术性利益。`Publisher's note` 是出版方模板文字，与本文内容无关；`Author contributions` 写"HZ wrote the initial draft. HZ and CY critically reviewed the manuscript"，其中 CY 在文首作者信息里没有对应姓名，读者无法知道第二位作者是谁。

### 可复现性：没有任何可以抓住的入口

全文没有数据可得性声明，没有代码或材料声明，没有注册号，也没有指向六篇文章 DOI 的链接。这在社论里通常被视为不必要，但本文的处境不同：它复述了至少八个具体数值，其中 OR 与置信区间会被下游引用。至少应给出六篇文章的完整题录，使读者能回到原始报告核对模型、样本与量表。

现有文本能确认的标识只有本文自己的 DOI 与四条题名。对一个以"把六项工作串起来"为任务的文本，这个可复现性水平等于零。

## 版本与同行评审状态

本文所据文本为 PMC 正文 HTML，不是出版方 PDF 排版版，因此没有页码、没有期刊页眉页脚，无法据版式判断它是出版方定稿还是接收稿。元数据中没有 peer_reviewed 字段。正文未附审稿历史、评审报告或编辑姓名，*Frontiers in neuroscience* 对 Research Topic 社论采用何种处理流程（是否外审、由谁约稿）在本文中没有交代，`Publisher's note` 里提到的"editors and the reviewers"是模板用语，不构成对本篇评审方式的说明。是否存在预印本、勘误、更正或版本更新，正文一字未提。可确认的只有 DOI 10.3389/fnins.2023.1207953 与四条参考文献题名；其余版本信息无法核实。

DeepSeek
