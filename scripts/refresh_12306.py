"""从 WorkBuddy 的 MCP 配置里读取 12306 服务，刷新站点中的真实车票快照。

用法（在项目根目录）：
    python scripts/refresh_12306.py

只查询，不购票；不采集任何身份证 / 手机号信息。
"""

import datetime
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
MCP_CONFIG = pathlib.Path.home() / ".workbuddy" / "mcp.json"
OUTPUT = ROOT / "docs" / "data" / "12306-weekend-2026-12-05-06.json"

TRIPS = [
    ("2026-12-05", "长春", "九江"),
    ("2026-12-06", "九江", "长春"),
]


def load_server_command():
    if not MCP_CONFIG.exists():
        raise SystemExit(f"找不到 MCP 配置：{MCP_CONFIG}")
    cfg = json.loads(MCP_CONFIG.read_text(encoding="utf-8"))
    server = cfg.get("mcpServers", {}).get("12306-mcp")
    if not server:
        raise SystemExit("MCP 配置里没有 12306-mcp 条目")
    command = server["command"]
    resolved = shutil.which(command)
    if not resolved and sys.platform == "win32":
        resolved = shutil.which(command + ".cmd")
    return [resolved or command] + server.get("args", [])


def send(proc, obj):
    proc.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
    proc.stdin.flush()


def read_response(proc, wanted_id, timeout=90):
    end = time.time() + timeout
    while time.time() < end:
        line = proc.stdout.readline()
        if not line:
            return None
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if msg.get("id") == wanted_id:
            return msg
    return None


def main():
    cmd = load_server_command()
    proc = subprocess.Popen(
        cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, encoding="utf-8", bufsize=1,
    )
    try:
        send(proc, {
            "jsonrpc": "2.0", "id": 1, "method": "initialize",
            "params": {
                "protocolVersion": "2025-06-18",
                "capabilities": {},
                "clientInfo": {"name": "ai-learning-journey", "version": "1.0"},
            },
        })
        if not read_response(proc, 1):
            raise SystemExit("MCP 服务初始化失败")
        send(proc, {"jsonrpc": "2.0", "method": "notifications/initialized"})

        trips = []
        for i, (date, frm, to) in enumerate(TRIPS, start=2):
            send(proc, {
                "jsonrpc": "2.0", "id": i, "method": "tools/call",
                "params": {
                    "name": "get-tickets",
                    "arguments": {
                        "date": date, "fromStation": frm, "toStation": to,
                        "format": "json",
                    },
                },
            })
            resp = read_response(proc, i)
            if not resp:
                raise SystemExit(f"{date} {frm}→{to} 查询超时")
            text = resp["result"]["content"][0]["text"]
            try:
                trains = json.loads(text)
            except json.JSONDecodeError:
                trains = []
            trips.append({"date": date, "from": frm, "to": to, "trains": trains})
            print(f"{date} {frm}→{to}：查到 {len(trains)} 趟直达车")

        result = {
            "source": "12306 官方余票查询接口（经 WorkBuddy MCP 12306-mcp）",
            "queried_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
            "route": "长春 ⇄ 九江（直达）",
            "note": "吉林站无直达；长春站有直达普速列车。价格与余票为查询时刻快照。",
            "trips": trips,
        }
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"已刷新：{OUTPUT}")
    finally:
        try:
            proc.stdin.close()
        except Exception:
            pass
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    main()
