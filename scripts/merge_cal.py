"""分片合并：先校验各片已写完且行数之和等于预期，再合并；不通过就拒合并。

用法：python scripts/merge_cal.py <校名> <预期总数>
校验项：
  1. 每个分片文件存在且最后一行是完整 JSON；
  2. 各片行数之和 == 预期总数；
  3. 合并后姓名无重复（分片按 i%shards 切分，理论上不应重复）。
"""
import glob
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    key, expect = sys.argv[1], int(sys.argv[2])
    parts = sorted(glob.glob(os.path.join(ROOT, "metadata", f"calibration_v2_{key}_s*.jsonl")))
    if not parts:
        print(f"{key}: 未找到分片，拒合并")
        return 1
    rows, counts = [], {}
    for p in parts:
        lines = [l for l in open(p, encoding="utf-8") if l.strip()]
        counts[os.path.basename(p)] = len(lines)
        for l in lines:
            try:
                rows.append(json.loads(l))
            except json.JSONDecodeError:
                print(f"{key}: {p} 存在未写完的行，拒合并")
                return 1
    for p, c in counts.items():
        if c == 0:
            print(f"{key}: {p} 为空（分片未写完），拒合并")
            return 1
    if len(rows) != expect:
        print(f"{key}: 分片行数之和 {len(rows)} != 预期 {expect}，拒合并")
        return 1
    names = [(r["name"], r.get("department", "")) for r in rows]
    if len(set(names)) != len(names):
        print(f"{key}: 合并后（姓名+科室）重复，拒合并")
        return 1
    dst = os.path.join(ROOT, "metadata", f"calibration_v2_{key}.jsonl")
    with open(dst, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"{key}: 分片 {counts} 合计 {len(rows)} == {expect}，已合并 -> {os.path.basename(dst)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
