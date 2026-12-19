# PID 35078991 · 写作、报告规范与可复现性

## 关键方法学参数缺失

本文作为 Nature Communications 的高通量筛选论文，可复现性高度依赖于**完整披露筛选的所有参数**。但以下参数在正文中缺失或仅模糊提及：

**sgRNA 文库构建**：7999 个 sgRNA + 1000 个非靶向对照的合成供应商（虽然 Methods 提到由 GENEWIZ 合成，但合成的寡核苷酸 pool 的具体设计方法——是否有 GC 含量过滤、是否避免了 TTTT 终止子、是否有 poly-A/T 延伸——都没有披露）。对于 ABE sgRNA，编辑窗口和 PAM 位置的设计规则是什么？是否要求 m6A 位点的 A 位于编辑窗口（通常 4–8 位）且 PAM NGG 位于 m6A 下游的适当位置？Methods 中只有"sliding the editing window for every single nucleotide"这一模糊描述。

**筛选的 MOI 和细胞数**：每个 sgRNA 感染的目标细胞数是多少？MOI 是 0.3（Methods 中提到 A549 使用 0.3），hESC 是否同样使用？筛选开始时的总细胞数、day 3 FACS 分选的细胞数、测序用的 DNA 量——这些数字对于判断筛选的覆盖度和统计功效至关重要，但正文完全没有报告。

**测序参数**：HiSeq2000 测序是 single-end 还是 paired-end？read length 是多少？每个样本的测序深度是多少？文中只提到"single-step PCR protocol"和"HiSeq2000"，没有给出任何可复现性的关键参数。

## 图表标注

### Fig. 1 和 Fig. 2 的示意图与实际实验

Fig. 1a 是 ABE 编辑 m6A 位点的原理示意图，展示了"编辑 m6A site 的 A → G substitution → RNA 上这个位置不再是 A 所以 m6A 无法修饰"这一逻辑。但文中没有在图注中明确说明**编辑窗口和 PAM 的相对位置**——对于不熟悉 ABE 机制的读者，这张图可能会留下"sgRNA 怎么选的"的疑问。

Fig. 3 的筛选流程图中，FACS 分选"~6% cells with the lowest or highest CXCR4 expression"——这个 "~6%" 是预实验确定的阈值（类似 top 6% 和 bottom 6%），还是根据 sgRNA 计数 vs. 细胞数优化的结果？如果是后者，这个 6% 的选择会显著影响后续 MAGeCK 的统计功效。

## 写作风格

### "证明"与"提示"的措辞边界

文中在 Discussion 中使用了"demonstrated"、"established"等强措辞，而在描述 215 个"功能 m6A 位点"时又说"identified 78 sgRNAs enriched"和"137 sgRNAs enriched"。但"sgRNA 富集"≠"这个 sgRNA 编辑的 m6A 位点是功能位点"——这个逻辑跳跃没有被任何中间证据（编辑效率验证、m6A 清除验证）桥接。文中在 Abstract 和 Discussion 中更倾向于使用后者的强措辞（"paves the way for functional studies of m6A at individual m6A site level"），这对于只有 3/215 个位点完成完整机制链验证的论文来说，措辞略过强。

## 可复现性

### 数据与代码

论文在"Data availability"中声明：
- 原始测序数据存入 GEO（GSE179980）；
- sgRNA 文库设计和分析脚本在 GitHub（https://github.com/ZJRen9/CRISPR_screen_effective_m6ASite）；
- 所有 sgRNA 序列在 Supplementary Table 1。

这三点都披露了，但 GEO  accession 的访问权限（是否需要受控访问）、GitHub 仓库的完整度（是否包含 MAGeCK 的完整调用参数、是否包含 sgRNA FASTQ 的全部序列）——正文中没有进一步说明。

### sgRNA 和引物序列

Supplementary Table 1–3 应该包含所有 sgRNAs、shRNAs、siRNAs 的序列。但正文中 Methods 部分说"sgRNAs, shRNAs, or crRNAs sequences used in this study were provided in Supplementary Table 1"——读者无法直接在正文中看到这些序列，只能去 Supplementary Data 查看。对于 7999 个 sgRNA 来说，这可能占用 Supplementary Data 的空间，但至少应该在 GitHub 仓库中有方便下载的 FASTQ 文件。

## 版本与同行评审状态

本文档作为第三方批判写作，其依据是 PDF 抽全文本。批次清单的 metadata 中无 peer_reviewed 字段，因此无法核实该论文是否经过了正式的同行评审流程、接受的评审意见、或是否存在修订过程。仅能确认该论文在 Nature Communications（2022, vol. 13:478）上在线发表。

DeepSeek
