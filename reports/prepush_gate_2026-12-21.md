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

**未推送但未处理的本地分支**：`feat/hebmu-attrib`（`679cf4c`，2026-12-19，b02 期北医 DOI 回验）。它不属于本采集线，且内容已被 main 超越：`scripts/fetch_oa2.py` 在 main 上比该分支多 194 行，`reports/oa_integrity_audit.md` main 侧更新 16 行。强推会回退代码，因此**未推送、未开 PR**，在此登记待人工决定（删除或单独整理）。其余无上游的本地分支（`feat/b02-*`、`oa/*` 等）均已包含在 main 中。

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

本轮未修改任何报告正文，只新增门禁脚本与说明。

## 4. 不能主张

1. 门禁只查行首字面标记，不判断语义层面的冲突（如两段内容互相矛盾但没有标记）。
2. 门禁不覆盖二进制与大语料快照；`TEXT_EXT` 之外的扩展名不扫描。
3. 扫描 229 个文件 sha256 一致，只证明本地与 `origin/main` 当前快照一致，不证明历史提交未被改写。
4. `feat/hebmu-attrib` 未推送是人工判断（内容已被 main 超越），不代表该分支没有独立价值。

DeepSeek
