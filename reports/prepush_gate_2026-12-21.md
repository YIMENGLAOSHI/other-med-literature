# 推送前核验与冲突标记门禁（2026-12-21）

## 1. 本地与 `origin/main` 的一致性核验

| 项 | 结果 |
|---|---|
| 工作树 | 干净（`git status --porcelain` 0 行） |
| 当前 HEAD | `e884dc6`（b17 提交，已随 PR #76 合入） |
| `origin/main` | `66f4282`（Merge pull request #76） |
| 未推送 commit | 0（`origin/main..HEAD` 为空） |
| 未合并的远端分支 | 0（`git branch -r --no-merged origin/main` 为空，b17 分支保留未删） |
| 全树差异 | 0 文件（`git diff --name-only origin/main` 为空） |
| `reports/` + `roster/` 逐文件 sha256 | 229 个文件全部一致，0 处不符 |

比对方法：对 `git ls-tree -r --name-only origin/main reports roster` 的每个文件，取 `git cat-file blob origin/main:<path>` 与工作树文件各自 sha256；两侧都先做 `tr -d '\r'`，以排除 CRLF/LF 差异（本仓库里该差异只出现在 `PROVENANCE.csv`，去掉行尾 CR 后 sha256 相同：`a06e8d02…69ae9`，10,899 行对 10,899 行）。

**已处置的本地分支**：`feat/hebmu-attrib`（`679cf4c`，2026-12-19，b02 期北医 DOI 回验）不属于本采集线，经复核确认无 main 缺失的独立改动后，已按用户决定删除（`git branch -D`）。复核证据：

| 文件 | 分支侧状态 | 与 main 的关系 |
|---|---|---|
| `scripts/fetch_oa2.py` | 新增 `DOIRE` / `file_doi` / `verify`，并在主流程里丢弃 DOI 不符文件 | main 已有同一套实现且更完整（多 `no_text_layer` 分支，main 侧共 194 行新增） |
| `metadata/oa_manifest_北医.jsonl` | 30 条 | 30 个 pid 全部在 main 的 188 条里，0 个独有；30 条记录的 `path` / `sha256` 与 main 全部不同，属回填正确全文前的旧版本 |
| `critiques/_batches/北医_batch01.txt` | 空（0 个 pid） | main 保留 30 个 pid；分支没有 main 之外的 pid（`branch_only = 0`），清空队列只是当年重跑后的中间态 |
| `reports/oa_integrity_audit.md` | 多 12 行「重判（权威位置取 DOI）」4 篇表格 | main 已有更晚的「复核更正（PR #21 合并后）」章节，覆盖同一批 24 篇并纠正了早期判定口径；12 行属过期阶段性快照 |

`git cherry main feat/hebmu-attrib` 显示 `+ 679cf4c`（补丁不等价），但逐文件核对后，差异全部是「main 更新覆盖」或「分支仅缺 main 的后续修复」，没有可独立保留的改动。其余无上游的本地分支（`feat/b02-*`、`oa/*` 等）均已包含在 main 中。

**远端同名分支已删除**：删除前先确认 `git merge-base --is-ancestor 6a0b0cb origin/main` 返回 **0**（已完全并入），随后于 **2026-12-21 17:25（+0800）** 执行 `git push origin --delete feat/hebmu-attrib`。记录：

| 项 | 值 |
|---|---|
| 被删远端分支 | `feat/hebmu-attrib` |
| 原 SHA | `6a0b0cb4e95001539ff586bb5ef7d7971447cb94` |
| 删除时间 | 2026-12-21 17:25（+0800；删除前 17:25:03，删除后核验 17:25:14） |
| 删除前 `origin/main` | `6702b374731df80481ce2b11aec1e843b178a253` |
| 删除后 `origin/main` | `6702b374731df80481ce2b11aec1e843b178a253`（未变） |
| 删除后验证 | `git ls-remote --heads origin` 无该分支，GitHub API `/branches/feat/hebmu-attrib` 返回 404 |

该远端分支与本地被删的 `679cf4c` 不是同一 commit，但 `origin/main..origin/feat/hebmu-attrib` 为 0 个 commit、diff 为空，确认无独有内容后才删除。

## 2. 冲突标记门禁（本轮新增）

入库文件：

- `scripts/check_conflict_markers.py`：检查器；
- `scripts/git-hooks/pre-push`：pre-push 钩子，调用检查器；
- `scripts/git-hooks/README.md`：用法说明。

规则（只认行首，避免误伤正文里的反引号示例）：

| 标记 | 判定 |
|---|---|
| `<<<<<<<` | 行首出现即违规 |
| `=======` | 行首且恰好七个等号（可带行尾空白）才违规 |
| `>>>>>>>` | 行首出现即违规 |

默认扫描本轮变更（`origin/main...HEAD` + 暂存区 + 工作树）里的文本文件，扩展名白名单见脚本 `TEXT_EXT`；命中逐条打印 `文件:行号: 标记` 并以退出码 1 结束。支持 `--base`、`--all`、指定文件三种用法。

安装：

```bash
git config core.hooksPath scripts/git-hooks
```

实测：

| 用例 | 结果 |
|---|---|
| 构造 3 处标记的临时文件 | 命中 3 处（第 2/4/6 行），退出码 1 |
| 无扩展名的 `pre-commit` 含 `<<<<<<<` | 命中 1 处，退出码 1（钩子脚本本身也在扫描范围） |
| `--all` 扫全仓 10,447 个已跟踪文本文件 | 命中 0 处，退出码 0 |

## 3. 最近批次报告文件的同类残留复查

- 对 main 上 `reports/` 165 个文件、`roster/` 64 个文件及 `metadata/*.jsonl` 做行首 `<<<<<<<` / `>>>>>>>` / 精确 `=======` 扫描：**0 处残留**。
- 唯一的同类残留是 b16 合并时留在 `reports/PROJECT_STATUS_2026-12-21.md` 的 3 处标记（第 121/319/431 行），已在 b17 轮（PR #76）删除，两侧内容全部保留；本轮复核确认该文件已无行首标记。
- `critiques/_texts/*.txt` 与 `snapshots/*.html` 里存在长串 `=====`（30–45 个等号）作为正文分隔线或 HTML 注释边界，不属于冲突标记；门禁按“恰好七个等号”判定，不会误报。

本轮只新增门禁脚本、用法说明与这份核验报告，未改动其它报告正文；第三节复查结论不变。

## 4. 不能主张

1. 门禁只查行首字面标记，不判断语义层面的冲突（如两段内容互相矛盾但没有标记）。
2. 门禁不覆盖二进制与大语料快照；`TEXT_EXT` 之外的扩展名不扫描。
3. 扫描 229 个文件 sha256 一致，只证明本地与 `origin/main` 当前快照一致，不证明历史提交未被改写。
4. 删除 `feat/hebmu-attrib` 的依据是“逐文件核对后其内容均被 main 覆盖”，不等于该分支当年的中间产物没有史料价值；该 commit 仍可从本地 reflog 找回（`679cf4c`）。
5. 远端 `feat/hebmu-attrib` 已删除，本次未改动 `origin/main`（删除前后均为 `6702b374…`）；远端分支删除后无法从 GitHub 恢复，本地 `679cf4c` 仅存于 reflog，二者不是同一 commit。

DeepSeek
