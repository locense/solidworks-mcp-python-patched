"""The optional demo accepts user-selected paths without connecting in CLI tests."""

from __future__ import annotations

import json
import runpy
from pathlib import Path

import pytest


def test_pack_and_go_demo_uses_supplied_paths(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    script = Path(__file__).resolve().parents[2] / "scripts/wifi_pack_and_go_demo.py"
    main = runpy.run_path(str(script))["main"]
    source = tmp_path / "assembly.SLDASM"
    source.touch()
    output = tmp_path / "copied-assembly"
    calls = []

    async def build(selected_source: Path, selected_output: Path) -> dict[str, str]:
        calls.append((selected_source, selected_output))
        selected_output.mkdir()
        return {"status": "success"}

    monkeypatch.setitem(main.__globals__, "build_pack_and_go", build)
    assert main(["--source", str(source), "--output-dir", str(output)]) == 0
    assert calls == [(source.resolve(), output.resolve())]
    assert json.loads((output / "pack_and_go_report.json").read_text()) == {
        "status": "success"
    }
    assert main(["--source", str(tmp_path / "missing.SLDASM")]) == 2
    assert len(calls) == 1
