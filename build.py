#!/usr/bin/env python3
"""把 accounts.csv 生成为自包含的 docs/index.html（GitHub Pages 发布目录）。

用法：
    python3 build.py                  # 默认读取 accounts.csv，输出到 docs/index.html
    python3 build.py 导出.csv 输出.html
"""
import csv
import datetime
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
FIELDS = ["名称", "微信号", "领域", "简介", "更新频率", "公众号链接", "资料链接", "负责人", "备注"]


def main():
    src = Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / "accounts.csv"
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else BASE / "docs" / "index.html"

    with src.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))

    items = []
    for row in rows:
        item = {k: (row.get(k) or "").strip() for k in FIELDS}
        if item["名称"]:
            items.append(item)

    payload = {
        "updated": datetime.date.today().isoformat(),
        "items": items,
    }
    html = (BASE / "template.html").read_text(encoding="utf-8")
    html = html.replace("/*__DATA__*/null", json.dumps(payload, ensure_ascii=False))

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print(f"已生成 {out}（{len(items)} 条）")


if __name__ == "__main__":
    main()
