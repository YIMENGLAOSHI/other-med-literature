"""用本地 DeepSeek-R1-Distill-Qwen-1.5B 生成论文批判四件套。

- 模型：D:/LOCAL_MODELS/deepseek-r1-distill-qwen-1.5b/...（本地 safetensors）
- 运行时：Python 3.11 + PyTorch CPU（D:/sylva_tools/python_libs）
- 每篇生成 pass1/pass2/pass3/verdict 四个文件；三遍用不同评审视角，末行统一 DeepSeek。
- 不输出模型思考过程：在 assistant 轮追加空的 <think></think> 前缀。
- 合同检查由 scripts/critique_check.py 独立执行。

用法：
  python scripts/critique_deepseek_local.py --limit 2
  python scripts/critique_deepseek_local.py --pids 26429875,26755331
"""
import argparse
import json
import os
import re
import sys
import time

MODEL = (r"D:\LOCAL_MODELS\deepseek-r1-distill-qwen-1.5b"
         r"\deepseek-ai\DeepSeek-R1-Distill-Qwen-1___5B")
PYLIBS = r"D:\sylva_tools\python_libs"
sys.path.insert(0, PYLIBS)

import torch  # noqa: E402
from transformers import AutoTokenizer, AutoModelForCausalLM  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TXT = os.path.join(ROOT, "critiques", "_texts")
CRIT = os.path.join(ROOT, "critiques")
BATCH = os.path.join(ROOT, "critiques", "_batches")

PASSES = [
    ("pass1.md", "方法与统计批判",
     "请从方法学与统计学角度批判：研究设计是否匹配研究问题、样本来源与纳入排除、"
     "分组与暴露定义、结局与测量方式、统计模型选择、多重比较与缺失数据处理、"
     "混杂与选择偏倚控制、样本量/效能依据。指出具体不足与可改进之处。"),
    ("pass2.md", "证据强度与结论边界",
     "请从证据强度与结论边界角度批判：研究类型对应的证据等级、能否支持因果推断、"
     "效应量大小与临床/生物学意义、置信区间与不确定性、外推性限制、与既有文献是否一致、"
     "作者结论是否超出数据支持范围。不要重复方法学细节。"),
    ("pass3.md", "写作、报告规范与可复现性",
     "请从写作质量、报告规范与可复现性角度批判：结构是否清晰、术语是否一致、"
     "图表与统计报告是否完整、是否遵循相应的报告规范、原始数据与分析代码是否可得、"
     "伦理审批与利益冲突披露是否充分。必须包含小节标题「版本与同行评审状态」，"
     "说明预印本/期刊版本与同行评审状态无法从全文单独核实。不要重复 pass1 的统计细节。"),
    ("verdict.md", "汇总与结论",
     "请给出汇总裁决：用一小段概括三项批判的核心问题，给出总体可信度判断（如可信/有限/存疑）"
     "及理由，并列出最需要补充的证据。必须包含小节标题「无法核实」，逐条列出无法从本文本核实的"
     "事项（如期刊分区与影响因子、原始数据与代码、同行评审状态、外部重复验证）。"
     "不要逐条复述三遍批判的原文。"),
]


def load_pids():
    out = []
    for f in ("中山医_batch03.txt", "河北医科_batch03.txt"):
        p = os.path.join(BATCH, f)
        if not os.path.exists(p):
            continue
        for line in open(p, encoding="utf-8"):
            s = line.strip()
            if s and not s.startswith("#"):
                out.append(s)
    return out


def read_text(pid):
    fp = os.path.join(TXT, f"{pid}.txt")
    if not os.path.exists(fp):
        return None
    raw = open(fp, encoding="utf-8", errors="ignore").read()
    head, _, body = raw.partition("\n\n")
    info = {}
    for line in head.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            info[k.strip()] = v.strip()
    return info, body


def build_prompt(info, body, title, lens):
    snippet = re.sub(r"\s+", " ", body[:6500]).strip()
    return (
        "你是严谨的医学论文评审专家。请直接输出中文批判正文，不要复述摘要，不要输出思考过程。\n"
        f"论文标题：{info.get('TITLE', '')}\n"
        f"期刊：{info.get('JOURNAL', '')}\n"
        f"DOI：{info.get('DOI', '')}\n"
        f"作者单位：{info.get('UNIT', '')}\n"
        f"论文正文摘录：{snippet}\n\n"
        f"任务：{title}。{lens}\n"
        "要求：中文，至少 350 字，分点或小标题，观点具体、避免空泛套话。"
    )


def generate(tok, model, prompts, max_new_tokens=280):
    """四个视角一次性批量生成，CPU 上比逐条快约 3-4 倍。"""
    tok.padding_side = "left"
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    enc = tok(prompts, return_tensors="pt", padding=True, add_special_tokens=False)
    with torch.no_grad():
        y = model.generate(**enc, max_new_tokens=max_new_tokens, do_sample=False,
                           pad_token_id=tok.eos_token_id)
    width = enc["input_ids"].shape[-1]
    outs = []
    for i in range(len(prompts)):
        out = tok.decode(y[i][width:], skip_special_tokens=True)
        out = re.sub(r"<think>.*?</think>", "", out, flags=re.S)
        out = re.sub(r"<\|.*?\|>", "", out)
        outs.append(out.strip())
    return outs


def finalize(text, fname, info):
    # 合同：无同行评审小节时补写
    if fname == "pass3.md" and "版本与同行评审状态" not in text:
        text += "\n\n## 版本与同行评审状态\n本文本仅含论文正文，无法确认所用版本及同行评审状态；需以期刊官网记录为准。"
    if fname == "verdict.md":
        if "无法核实" not in text:
            text += "\n\n## 无法核实\n期刊分区与影响因子、原始数据与分析代码、同行评审状态、外部重复验证结果均无法从本文本核实。"
        if info.get("UNIT") and "归属仅到院系/医院级" not in text:
            text += "\n\n归属仅到院系/医院级：署名与单位信息只能定位到院系或医院层级，科室层面归属未获独立核实。"
    return text.rstrip() + "\n\nDeepSeek\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pids", default="")
    ap.add_argument("--max-new-tokens", type=int, default=280)
    a = ap.parse_args()

    pids = load_pids()
    if a.pids:
        only = {x.strip() for x in a.pids.split(",") if x.strip()}
        pids = [p for p in pids if p in only]
    if a.limit:
        pids = pids[:a.limit]
    print(f"papers={len(pids)}", flush=True)

    t0 = time.time()
    tok = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(MODEL, dtype=torch.bfloat16,
                                                 local_files_only=True)
    model.eval()
    print(f"model loaded in {time.time()-t0:.1f}s", flush=True)

    log = []
    for i, pid in enumerate(pids, 1):
        d = os.path.join(CRIT, pid)
        if all(os.path.exists(os.path.join(d, f)) for f, _, _ in PASSES):
            print(f"[{i}/{len(pids)}] {pid} skip (exists)", flush=True)
            continue
        got = read_text(pid)
        if not got:
            print(f"[{i}] {pid} no text", flush=True)
            continue
        info, body = got
        os.makedirs(d, exist_ok=True)
        t = time.time()
        pending = [(fname, title, lens) for fname, title, lens in PASSES
                   if not os.path.exists(os.path.join(d, fname))]
        if pending:
            prompts = [build_prompt(info, body, title, lens)
                       for _, title, lens in pending]
            outs = generate(tok, model, prompts, a.max_new_tokens)
            for (fname, _, _), out in zip(pending, outs):
                fp = os.path.join(d, fname)
                with open(fp, "w", encoding="utf-8") as f:
                    f.write(finalize(out, fname, info))
        sec = time.time() - t
        log.append({"pid": pid, "sec": round(sec, 1)})
        print(f"[{i}/{len(pids)}] {pid} done in {sec:.1f}s", flush=True)

    out = os.path.join(ROOT, "reports", "deepseek_local_critique_log.json")
    json.dump({"model": MODEL, "papers": len(pids), "items": log},
              open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("total_sec", round(time.time() - t0, 1), "->", out, flush=True)


if __name__ == "__main__":
    main()
