# 计数口径（硬规则）

自 2026-12-19 起，本仓任何关于“有 PDF / 有全文 / 已抓到”的计数，**只认 `os.path.exists(path)` 通过的行**。统一出口是 `scripts/common.py` 里的 `count_local_files()`，不得再用别的方式凑数。

## 规则

1. **算“有全文”的，只有一条判据**：manifest 行给出的 `path`（或 `papers/oa/<pid>.pdf` / `<pid>.xml`）在磁盘上真实存在。
2. **以下都不算“有全文”**，只能作为抓取过程的中间状态描述：
   - `access=oa` 标记（元数据判定“开放获取”，不等于已下载）；
   - `representatives_*.jsonl` 里的 `pdf_path` 字段（历史路径，文件可能不存在）；
   - manifest 的 `status=ok`（表示该轮请求未报错，不等于文件落盘）；
   - 抓取日志里的“成功”条数。
3. 同一 pid 有多条路径（`.pdf` + `.xml`）只计 1 篇。
4. 报数时必须同时给出分母与缺失原因分布，例如“中山医 31/54 有实体文件，缺 23 篇（http_403 17、throttled 11、ok 无文件 24 中部分重复、doi_mismatch 2）”，不允许只报“有 35 篇”。

## 用法

```bash
python3 scripts/common.py 中山医          # 单校
python3 scripts/common.py                # 三校分组前的原始行统计
```

```python
import sys, os
sys.path.insert(0, "scripts")
import common
done = {d for d in os.listdir("critiques")
        if os.path.isdir("critiques/" + d) and not d.startswith("_")}
r = common.count_local_files("中山医", done=done)
# r["local"]       有实体文件的篇目数
# r["todo_local"]  有实体文件且尚未批判的篇目数（排批唯一合法依据）
# r["by_status"]   各抓取状态分布
# r["no_file"]     无实体文件的 pid 列表
```

## 本轮实测（2026-12-19，main `36915d3`）

| 学校 | 篇目（pid 去重） | 有实体文件 | 无文件 | 有文件且未批判 | 状态分布（按 pid） |
|---|---:|---:|---:|---:|---|
| 北医 | 62 | 62 | 0 | 0 | ok 62 |
| 中山医 | 47 | 24 | 23 | 0 | http_403 17、throttled 11、ok 17、doi_mismatch 2 |
| 河北医科 | 42 | 13 | 29 | 0 | http_403 23、ok 13、doi_mismatch 6 |
| 合计 | 151 | 99 | 52 | 0 | — |

说明：manifest 同一 pid 可能有多行（多轮抓取），计数一律按 pid 去重；中山医 54 行对应 47 篇。状态取该 pid 最“坏”的一行。

结论：仓内“有全文但未批判”的篇目为 **0**，下一批必须等新文件落盘；排批时只看 `todo_local`，不看 `access=oa` 的标记数。

> 2026-12-19 补正：`count_local_files()` 首版按 manifest 行计数，中山医报 `local=31`、`paths` 只有 24 个 pid，自相矛盾；已改为按 pid 去重，正确值为 24/47（见 `fix/count-dedup`）。

## 背景（为什么会定这条规则）

2026-12-19 我在汇报中把 `access=oa` 的标记数（中山医 57、河北医科 13）当成了“有 pdf 的篇数”，据此排了 30 篇的批次，实际落盘只有 4 篇与 1 篇，批次因此只完成 4 篇与 1 篇（PR #16、#17）。此后所有计数走 `count_local_files()`，并在 PR/汇报里同时写清分母与缺失原因。

DeepSeek
