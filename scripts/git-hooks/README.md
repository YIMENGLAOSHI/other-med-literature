# 冲突标记门禁（pre-push）

目的：阻止 b16 那种「合并冲突标记被当正文提交进 main」的情况再次发生。

## 规则

只认行首，三种标记各算一处违规：

| 标记 | 判定 |
|---|---|
| `<<<<<<<` | 行首出现即违规（可带分支名） |
| `=======` | 行首且**恰好七个等号**（可带行尾空白）才违规 |
| `>>>>>>>` | 行首出现即违规（可带分支名） |

正文里被反引号包住的示例（如 `` `<<<<<<<` ``）不算，因为它们不在行首。
Markdown setext 一级标题用 `=======` 作下划线会被判违规；本项目统一用 `#` 标题。

扫描范围默认是本轮变更（`origin/main...HEAD` + 暂存区 + 工作树）中的文本文件；
扩展名白名单在 `scripts/check_conflict_markers.py` 的 `TEXT_EXT`，另外把无扩展名的
Git 钩子（`pre-push`、`pre-commit`、`commit-msg`）也按文本处理。

## 用法

```bash
python3 scripts/check_conflict_markers.py                 # 本轮变更
python3 scripts/check_conflict_markers.py --base main     # 指定基线
python3 scripts/check_conflict_markers.py --all           # 全部已跟踪文本文件
python3 scripts/check_conflict_markers.py reports/a.md    # 指定文件
```

发现违规时逐条打印 `文件:行号: 标记`，并以退出码 1 结束。

## 安装为 pre-push 钩子

```bash
git config core.hooksPath scripts/git-hooks
```

之后每次 `git push` 都会自动执行 `scripts/git-hooks/pre-push`，命中即中止推送。
不想装钩子时也可在推送前手动跑一次上面的命令。
