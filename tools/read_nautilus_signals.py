#!/usr/bin/env python3
"""Copy the newest nautilus-integration daily file into data.json.

Paper only. Reads signals/daily_YYYY-MM-DD.json and replaces the nautilus
object. Does not write a signal file, call a broker, or import nautilus_trader.

A field the daily file does not contain stays null. Prices mentioned inside
a reason string are not copied into entry, stop, or target.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

DAILY_NAME = re.compile(r"^daily_(\d{4}-\d{2}-\d{2})\.json$")

BLANK_ROW = {
    "conviction": None,
    "entry": None,
    "stop": None,
    "target": None,
    "size_pct": None,
    "invalidation": None,
    "source": None,
    "timestamp": None,
    "status": None,
    "active": None,
}


def _text(value):
    if not isinstance(value, str):
        return None
    stripped = value.strip()
    return stripped or None


def newest_daily(signals_dir: Path) -> Path:
    if not signals_dir.is_dir():
        raise FileNotFoundError(f"signals directory not found: {signals_dir}")
    files = []
    for path in signals_dir.glob("daily_*.json"):
        if path.is_file() and DAILY_NAME.match(path.name):
            files.append(path)
    if not files:
        raise FileNotFoundError(f"no signals/daily_YYYY-MM-DD.json in {signals_dir}")
    files.sort(key=lambda path: path.name)
    return files[-1]


def map_signal(raw) -> dict:
    """Map one daily-file row. Missing keys stay null. No default side."""
    if not isinstance(raw, dict):
        raw = {}
    instrument = _text(raw.get("instrument_id")) if "instrument_id" in raw else None
    symbol = None
    if instrument:
        symbol = instrument.split(".", 1)[0] or None
    row = {
        "symbol": symbol,
        "instrument_id": instrument,
        "direction": _text(raw.get("side")) if "side" in raw else None,
        "confidence": raw.get("confidence") if "confidence" in raw else None,
        "size_hint": _text(raw.get("size_hint")) if "size_hint" in raw else None,
        "reason": _text(raw.get("reason")) if "reason" in raw else None,
    }
    if isinstance(row["confidence"], str):
        row["confidence"] = _text(row["confidence"])
    row.update(BLANK_ROW)
    return row


def build_panel(path: Path, payload: dict, previous: dict | None) -> dict:
    previous = previous if isinstance(previous, dict) else {}
    match = DAILY_NAME.match(path.name)
    signal_date = match.group(1) if match else None
    generated_at = _text(payload.get("generated_at")) if "generated_at" in payload else None
    source = _text(payload.get("source")) if "source" in payload else None
    rows = []
    signals = payload.get("signals")
    if isinstance(signals, list):
        for item in signals:
            if isinstance(item, dict):
                rows.append(map_signal(item))
    note = f"Read from signals/{path.name}"
    if generated_at:
        note += f", generated {generated_at}"
    note += ". Entry, stop, target, and fills are blank."
    status = f"Signal file {signal_date}" if signal_date else None
    return {
        "status": status,
        "signal_date": signal_date,
        "signal_file": f"signals/{path.name}",
        "generated_at": generated_at,
        "note": note,
        "automation": previous.get("automation") or "Daily at 09:00 America/New_York",
        "repo": previous.get("repo") or "https://github.com/ysalem2404/nautilus-integration",
        "mode": previous.get("mode") or "paper / research",
        "source": source,
        "health": "No paper results.",
        "signals": rows,
    }


def load_daily(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        payload = json.load(handle)
    if not isinstance(payload, dict):
        raise ValueError(f"{path} is not a JSON object")
    return payload


def write_data(data_path: Path, panel: dict) -> None:
    with data_path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"{data_path} is not a JSON object")
    data["nautilus"] = panel
    text = json.dumps(data, indent=2, ensure_ascii=True) + "\n"
    tmp = data_path.with_suffix(data_path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(data_path)


def apply(signals_dir: Path, data_path: Path) -> dict:
    path = newest_daily(signals_dir)
    payload = load_daily(path)
    with data_path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    previous = data.get("nautilus") if isinstance(data, dict) else None
    panel = build_panel(path, payload, previous)
    before = set()
    if signals_dir.is_dir():
        before = {item.name for item in signals_dir.iterdir()}
    write_data(data_path, panel)
    after = {item.name for item in signals_dir.iterdir()}
    if before != after:
        raise RuntimeError("signal directory changed; this reader must not write signals")
    return panel


def self_test() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        signals = root / "signals"
        signals.mkdir()
        older = {
            "generated_at": "2026-12-01T14:30:00Z",
            "source": "older",
            "signals": [{"instrument_id": "OLD.SIM", "side": "SELL", "confidence": 0.1, "size_hint": "large", "reason": "old"}],
        }
        newest = {
            "generated_at": "2026-12-03T14:35:00Z",
            "source": "Trader Expert (Nautilus Engine owner cycle)",
            "signals": [
                {
                    "instrument_id": "AAPL.SIM",
                    "side": "HOLD",
                    "confidence": 0.58,
                    "size_hint": "small",
                    "reason": "Trading ~$351 near highs; prefer confirmation above ~352-355.",
                },
                {"instrument_id": "MSFT.SIM", "confidence": 0.0},
                "skip-me",
            ],
        }
        (signals / "daily_2026-12-01.json").write_text(json.dumps(older), encoding="utf-8")
        (signals / "daily_2026-12-03.json").write_text(json.dumps(newest), encoding="utf-8")
        (signals / "daily_notes.json").write_text("{}", encoding="utf-8")
        data_path = root / "data.json"
        original = {
            "schema_version": 1,
            "meta": {"headline": "keep me", "score_note": "62.6"},
            "nautilus": {
                "status": "waiting for first signal cycle",
                "automation": "Daily at 09:00 America/New_York",
                "repo": "https://github.com/ysalem2404/nautilus-integration",
                "mode": "paper / research",
                "signals": [{"symbol": "BTC", "direction": "PENDING", "active": False}],
            },
        }
        data_path.write_text(json.dumps(original, indent=2) + "\n", encoding="utf-8")
        names_before = sorted(path.name for path in signals.iterdir())
        panel = apply(signals, data_path)
        names_after = sorted(path.name for path in signals.iterdir())
        assert names_before == names_after
        written = json.loads(data_path.read_text(encoding="utf-8"))
        assert written["meta"] == original["meta"]
        assert written["schema_version"] == 1
        assert panel["signal_date"] == "2026-12-03"
        assert panel["signal_file"] == "signals/daily_2026-12-03.json"
        assert panel["status"] == "Signal file 2026-12-03"
        assert "2026-12-03" in panel["status"]
        assert panel["generated_at"] == "2026-12-03T14:35:00Z"
        assert panel["source"] == "Trader Expert (Nautilus Engine owner cycle)"
        assert panel["health"] == "No paper results."
        assert len(panel["signals"]) == 2
        first = panel["signals"][0]
        assert first["symbol"] == "AAPL"
        assert first["instrument_id"] == "AAPL.SIM"
        assert first["direction"] == "HOLD"
        assert first["confidence"] == 0.58
        assert first["size_hint"] == "small"
        assert first["entry"] is None
        assert first["stop"] is None
        assert first["target"] is None
        assert first["size_pct"] is None
        assert "$351" not in json.dumps({k: first[k] for k in ("entry", "stop", "target")})
        assert "$351" in first["reason"]
        second = panel["signals"][1]
        assert second["direction"] is None
        assert second["direction"] != "HOLD"
        assert second["confidence"] == 0.0
        assert second["size_hint"] is None
        assert second["active"] is None
        symbols = [row["symbol"] for row in panel["signals"]]
        assert "BTC" not in symbols
        assert "PENDING" not in json.dumps(panel["signals"])
    print("self-test ok")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Map the newest Nautilus daily file into data.json.")
    parser.add_argument("--signals-dir", type=Path, help="Directory of signals/daily_YYYY-MM-DD.json files")
    parser.add_argument("--data", type=Path, default=Path("data.json"), help="Dashboard data.json to update")
    parser.add_argument("--self-test", action="store_true", help="Run mapping checks and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        self_test()
        return 0
    if args.signals_dir is None:
        parser.error("--signals-dir is required")
    if not args.data.is_file():
        print(f"data file not found: {args.data}", file=sys.stderr)
        return 2
    try:
        panel = apply(args.signals_dir, args.data)
    except (OSError, ValueError, json.JSONDecodeError, FileNotFoundError) as exc:
        print(str(exc), file=sys.stderr)
        return 2
    print(f"{panel['signal_file']} -> {args.data} ({len(panel['signals'])} rows, {panel['signal_date']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
