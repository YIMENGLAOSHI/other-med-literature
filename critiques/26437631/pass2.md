# 人肝细胞癌组织中具免疫抑制功能的 FOXP3⁺CD3⁺CD56⁺ 细胞群（*Scientific Reports*，2015）
证据基础：全文（*Scientific Reports*，2015；DOI: 10.1038/srep14757）

## 第二遍：证据强度与结论边界

### 被测试的抑制性细胞按 CD25 分选，而不是按 FOXP3

文中写得很直白："the majority of FOXP3+CD3+CD56+ cells were CD25+, whereas CD25 expression was hardly detected in FOXP3–CD3+CD56+ cells. Therefore, we used CD25 as a surrogate marker to obtain FOXP3-expressing CD3+CD56+ cells from TILs"。也就是说，进入抑制实验的是 CD3⁺CD56⁺CD25⁺ 细胞，而不是"经胞内染色确认 FOXP3 阳性"的细胞。这两者并不等价：活化后的效应 T 细胞同样高表达 CD25。文中没有给出分选后细胞的 FOXP3 阳性率回验，也没有做 CD25⁺ 但 FOXP3⁻ 的对照。标题与摘要却把"免疫抑制功能"直接安在 FOXP3⁺CD3⁺CD56⁺ 这个表型上，跨越了实际测量与命名之间的距离。

### TGF-β1 诱导的 FOXP3 是否稳定、是否具抑制功能并未被验证

Fig. 4c 显示 CD3⁺CD56⁺ 细胞在 anti-CD3/anti-CD28 加 TGF-β1（10 ng/ml）后 "a large percentage" 获得 FOXP3，第 4 天检测。活化 T 细胞上的 FOXP3 可以是一过性表达，撤去刺激后回落，且并不必然带来抑制功能。本文把 TGF-β1 处理后的整群细胞（未按 FOXP3 再分选）投入抑制实验，得到的抑制率无法区分来自"FOXP3⁺ 亚群"还是"TGF-β1 处理本身"。缺的关键实验是：TGF-β1 处理后分选 FOXP3⁺ 与 FOXP3⁻ 分别测抑制；以及撤去 TGF-β1 若干天后复测 FOXP3 与抑制能力。

### transwell 的一个结果被用来排除一整类机制

讨论写 "it is clearly cell contact-dependent, as physical separation from responder cells using transwell abolished the anti-proliferative activity of these cells. The cell contact-dependence argues against any substantial role of soluble inhibitory factors." 前半句有据（0.4 µm transwell，Fig. 4e），后半句是推论过度：transwell 只能说明"需要近距离"，不能排除短半衰期、局部高浓度的可溶性因子（如膜结合型 TGF-β、腺苷经 CD39/CD73 的局部生成），也不能排除细胞接触触发的下游分泌。作者随后又用 "mutually exclusive expression of FOXP3 versus perforin" 排除颗粒酶—穿孔素途径，用 "addition of exogenous IL-2 ... had no impact" 排除 IL-2 消耗，两条都属于"未观察到"而非"已排除"。四条排除叠起来，"细胞接触依赖"这一结论的支撑比字面弱。

### 预后关联被写得比数据更确定

讨论写 "the prevalence of FOXP3+CD3+CD56+ cells in TILs was found to be inversely correlated with patient survival"，并进一步说这些细胞 "may be the most important cell population playing suppressive roles in the progression of HCC"。"most important" 是在没有任何细胞类型间比较（Treg、MDSC、TAM 同时量化并放进同一模型）的情况下作出的。文中确实把 TILs 高低作为协变量放进 Table 2，但 TILs 是一个笼统指标，不等于 Treg 或 MDSC。要主张"最重要"，至少需要把几类抑制细胞放进同一个多变量模型比较各自的 HR。

### 作者自己的既往数据与本文机制相互抵触

讨论中有一段罕见的自陈："Conflicting data, however, are reported about the expression of TGF-β 1 in HCC. While elevated levels of TGF-β 1 are documented in some reports, we found reduced expression of TGF-β 1 mRNA in tumor versus adjacent non-tumor tissues. Although the reason for the discrepancy remains elusive, it questions to what extent TGF-β 1 is responsible for the accumulation of FOXP3+CD3+CD56+ cells in the tumor tissue."这段话说得很到位：如果瘤内 TGF-β1 转录是降低的，那么"TGF-β1 诱导瘤内 FOXP3⁺CD3⁺CD56⁺ 生成"这一机制就失去了体内的依据，剩下的只是体外现象。作者把这一矛盾写出来了，却仍让摘要保留 "TGF-β1 could effectively induce FOXP3 expression in CD3+CD56+ cells and the cells were thus endowed with a potent immunosuppressive capacity" 这一无保留的表述。

### 流式百分比与既往 IHC 文献的测量层次不同

讨论用四篇既往研究（35–38）支持"瘤内 FOXP3⁺ 细胞多则预后差"，并指出它们 "applied immunohistochemistry staining to assess FOXP3+ lymphocytes of HCC tissues, and further analysis for subpopulations of intratumoral FOXP3+ lymphocytes was not performed"。这个区分是准确的，也确实是本文的增量。但反向的推论没有做：IHC 计数的是"每视野 FOXP3⁺ 细胞数"，本文测的是"FOXP3 在 CD3⁺CD56⁺ 中的比例"，两者分母不同、可因 CD3⁺CD56⁺ 总量下降而同时升高。文中一处提到"higher levels of FOXP3+ cells were frequently associated with greater reduction of CD3+CD56+ cells"，并用第二种分组试图排除，但第二种分组的多变量结果并不显著（见第一遍）。

### 亚群定义与自己的 Vα24 数据打架

引言把 CD3⁺CD56⁺ 细胞定义为 "natural" T 细胞，依据是 "The majority of these cells, however, lack the expression of Vα24 TCR characteristic of invariant NKT cells"。但 Fig. 3a 的结果与此并不一致：作者写 "The comparable numbers of Vα24+ cells were observed among CD3+CD56+FOXP3+ versus CD3+CD56+FOXP3– cells (Fig. 3a), suggesting that the hepatic natural T cells and iNKT cells are equally susceptible to the induction of FOXP3 expression"。若 FOXP3⁺ 与 FOXP3⁻ 两群中 Vα24⁺ 细胞数相当，且 Vα24⁺ 细胞同样可获得 FOXP3，那么被本文命名为"FOXP3⁺CD3⁺CD56⁺ 自然 T 细胞"的这一群，本身就混入了 iNKT。文中没有给出 Vα24⁺ 在 FOXP3⁺ 群中的具体百分比，因此"新亚群"与"已知的 FOXP3⁺ iNKT"之间的边界并未划清。

### "首次报道"与治疗靶点的措辞

文中有两处优先权声明："To our knowledge, it was the first report of FOXP3-expressing CD3+CD56+ T cells arising under pathological conditions" 与结论段的 "reported for the first time"。前一处的限定是"病理条件下"，这与作者同时引用的 iNKT 表达 FOXP3 的文献（32–34）并不冲突，属合理限定。问题在结论段紧接着写 "they may represent a previously unrecognized target of immunotherapy for HCC"：从一个 34 例、单中心、回顾性的比例指标到一个免疫治疗靶点，中间缺的是功能干预（如清除该亚群后观察肿瘤生长）与因果链。用 "may represent" 是可接受的措辞，但放在结论末句，读者容易记住的是"新靶点"而不是"一个比例指标"。

### 无法核实（需补充材料）

分选后 CD3⁺CD56⁺CD25⁺ 细胞的 FOXP3 阳性率回验；TGF-β1 撤除后 FOXP3 与抑制功能的时程；是否做过 CD25⁺FOXP3⁻ 对照；四类抑制细胞（Treg、MDSC、TAM、本亚群）同模型比较；瘤内 TGF-β1 蛋白水平（而非仅 mRNA）；IHC 与流式在同一批标本上的配对比较；任何清除或阻断实验——正文与所据文本均未提供，本批判无法核实。

DeepSeek
