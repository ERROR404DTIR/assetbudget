#!/usr/bin/env python3
"""Scan static assets and enforce byte budgets."""
from __future__ import annotations
import argparse, json
from pathlib import Path

ASSET_EXTENSIONS={".css",".js",".mjs",".png",".jpg",".jpeg",".webp",".avif",".svg",".woff",".woff2",".ttf",".wasm"}
def scan(root: Path, max_file: int|None=None) -> dict:
    if not root.is_dir(): raise ValueError(f"Not a directory: {root}")
    files=[]
    for path in sorted(root.rglob("*")):
        if path.is_file() and path.suffix.lower() in ASSET_EXTENSIONS:
            size=path.stat().st_size
            files.append({"path":path.relative_to(root).as_posix(),"bytes":size})
    return {"root":str(root),"count":len(files),"total_bytes":sum(x["bytes"] for x in files),
            "files":files,"largest":sorted(files,key=lambda x:x["bytes"],reverse=True)[:10]}

def enforce(report: dict, max_total: int|None, max_file: int|None) -> list[str]:
    failures=[]
    if max_total is not None and report["total_bytes"]>max_total:
        failures.append(f"Total assets {report['total_bytes']} B exceed budget {max_total} B.")
    if max_file is not None:
        for item in report["files"]:
            if item["bytes"]>max_file: failures.append(f"{item['path']} is {item['bytes']} B; limit is {max_file} B.")
    return failures

def main() -> int:
    p=argparse.ArgumentParser(description="Check static asset size budgets.")
    p.add_argument("directory",type=Path); p.add_argument("--max-total",type=int); p.add_argument("--max-file",type=int); p.add_argument("--json",action="store_true")
    a=p.parse_args()
    if any(x is not None and x<0 for x in (a.max_total,a.max_file)): p.error("Budgets must be non-negative.")
    try: report=scan(a.directory); failures=enforce(report,a.max_total,a.max_file)
    except (OSError,ValueError) as exc: p.error(str(exc))
    report["failures"]=failures
    if a.json: print(json.dumps(report,indent=2))
    else:
        print(f"{report['count']} assets · {report['total_bytes']:,} bytes total")
        for item in report["largest"]: print(f"{item['bytes']:>10,}  {item['path']}")
        for failure in failures: print("BUDGET:",failure)
    return 1 if failures else 0
if __name__=="__main__": raise SystemExit(main())
