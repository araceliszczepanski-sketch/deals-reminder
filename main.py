#!/usr/bin/env python3
"""入口：抓公开优惠 -> 生成每日 markdown -> 可选推送。

用法:
  python3 main.py                # 生成 output/YYYY-MM-DD.md
  python3 main.py --push         # 生成并按环境变量推送
  python3 main.py --limit 20
"""
from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from deals_reminder.notify import push_all
from deals_reminder.render import render_markdown
from deals_reminder.sources import collect


def main() -> int:
    ap = argparse.ArgumentParser(description="薅羊毛优惠提醒")
    ap.add_argument("--limit", type=int, default=30, help="每个来源最多条数")
    ap.add_argument("--out", default="output", help="输出目录")
    ap.add_argument("--push", action="store_true", help="按环境变量推送")
    args = ap.parse_args()

    deals = collect(limit_per_source=args.limit)
    md = render_markdown(deals)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f"{date.today().isoformat()}.md"
    path.write_text(md, encoding="utf-8")
    (out_dir / "latest.md").write_text(md, encoding="utf-8")
    print(f"抓到 {len(deals)} 条，已写入 {path}")
    if args.push:
        print("推送结果:", push_all(f"薅羊毛日报 {date.today().isoformat()}", md) or "未配置推送渠道")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
