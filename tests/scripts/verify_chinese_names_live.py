"""Opt-in Chinese-name acceptance run on an already running SolidWorks 2026.

Run from the repository with its virtualenv; --output-dir must be a new folder.
Only documents created by this run are closed; saved evidence is kept there.
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from typing import Any

from fastmcp import Client

from solidworks_mcp.adapters.solidworks import default_entities
from solidworks_mcp.config import SolidWorksMCPConfig
from solidworks_mcp.selftest.cli import _start_server, precheck
from solidworks_mcp.selftest.results import tool_reply


async def verify(folder: Path) -> None:
    problem = precheck()
    if problem:
        raise RuntimeError(problem)
    folder.mkdir(parents=True, exist_ok=False)
    transcript: list[dict[str, Any]] = []
    owned_titles: set[str] = set()
    config = SolidWorksMCPConfig(
        mock_solidworks=False,
        solidworks_year=2026,
        toolsets="all",
        tool_mode="list",
        log_level="WARNING",
    )
    server = await _start_server(config)
    adapter = server.adapter
    com_adapter = adapter.adapter
    try:
        async with Client(server.mcp) as client:

            async def call(
                name: str, args: dict[str, Any] | None = None, success: bool = True
            ) -> dict[str, Any]:
                result = await client.call_tool(
                    name,
                    {} if args is None else {"input_data": args},
                    raise_on_error=False,
                )
                reply = tool_reply(result)
                transcript.append({"tool": name, "input": args, "reply": reply})
                print(name, reply.get("status"), flush=True)
                assert (reply.get("status") == "success") is success, reply
                if name == "verify_model" and success:
                    assert reply["verdict"] == "pass", reply
                if name in {"create_part", "create_drawing"} and success:
                    document = reply.get("part") or reply.get("drawing") or {}
                    if document.get("name"):
                        owned_titles.add(document["name"])
                return reply

            baseline = {
                d["title"]
                for d in (await call("list_open_documents")).get("documents", [])
            }
            try:
                await call("create_part", {"name": "中文名称验收"})

                def rename_planes() -> dict[str, str]:
                    renamed = {}
                    for alias, name in zip(
                        ("Front", "Top", "Right"),
                        ("中文正面", "中文顶面", "中文右面"),
                        strict=True,
                    ):
                        actual = default_entities.entity_name(com_adapter, alias)
                        feature = com_adapter.currentModel.FeatureByName(actual)
                        feature.Name = name
                        assert feature.Name == name
                        renamed[alias] = name
                    return renamed

                renamed = com_adapter._handle_com_operation(
                    "rename_acceptance_planes", rename_planes
                )
                assert renamed.is_success, renamed.error
                transcript.append({"renamed_planes": renamed.data})
                await call(
                    "create_sketch", {"plane": "上视基准面", "sketch_name": "中文轮廓"}
                )
                await call("add_rectangle", {"x1": -30, "y1": -20, "x2": 30, "y2": 20})
                sketch = await call("exit_sketch")
                assert sketch["sketch"]["name"] == "中文轮廓", sketch
                await call(
                    "create_extrusion",
                    {"sketch_name": sketch["sketch"]["name"], "depth": 10},
                )
                await call(
                    "verify_model",
                    {"volume_mm3": 24000, "bounding_box_mm": [60, 10, 40]},
                )
                part = folder / "中文零件.SLDPRT"
                await call("save_as", {"file_path": str(part)})
                await call("close_model", {"save": False})
                await call("open_model", {"file_path": str(part)})
                await call(
                    "verify_model",
                    {"volume_mm3": 24000, "bounding_box_mm": [60, 10, 40]},
                )
                await call(
                    "create_sketch",
                    {"plane": "前視基準面", "sketch_name": "繁体输入验收"},
                )
                await call("add_circle", {"center_x": 0, "center_y": 0, "radius": 2})
                sketch = await call("exit_sketch")
                assert sketch["sketch"]["name"] == "繁体输入验收", sketch
                # This independent sketch only tests naming. Remove it so
                # exported views contain the verified solid alone.
                await call("delete_feature", {"name": "繁体输入验收"})
                await call(
                    "verify_model",
                    {"volume_mm3": 24000, "bounding_box_mm": [60, 10, 40]},
                )
                await call("save_as", {"file_path": str(part), "overwrite": True})
                await call("create_drawing", {"name": "中文视图验收"})
                orientations = (
                    "前视",
                    "后视",
                    "左视",
                    "右视",
                    "上视",
                    "下视",
                    "等轴测",
                    "三轴测",
                    "二轴测",
                    "当前视图",
                    "前視",
                    "等角視",
                )
                for i, orientation in enumerate(orientations):
                    reply = await call(
                        "create_drawing_view",
                        {
                            "model_path": str(part),
                            "view_type": orientation,
                            "position_x": 50 + (i % 4) * 90,
                            "position_y": 60 + (i // 4) * 80,
                            "scale": 0.5,
                        },
                    )
                    assert reply["data"]["views_after"] == i + 1, reply
                    assert reply["data"]["scale_applied"] is True, reply
                await call(
                    "create_drawing_view",
                    {
                        "model_path": str(part),
                        "view_type": "front",
                        "orientation": "不存在的普通视图",
                    },
                    success=False,
                )
                drawing = folder / "中文视图验收.SLDDRW"
                await call("save_as", {"file_path": str(drawing)})
                await call("close_model", {"save": False})
                await call("open_model", {"file_path": str(drawing)})
                views = await call("list_drawing_views")
                assert len(views["views"]) == len(orientations), views
                await call("close_model", {"save": False})
                package = await call(
                    "generate_drawing_package",
                    {
                        "model_path": str(part),
                        "output_dir": str(folder / "中文工程图"),
                        "title": "中文安装板",
                        "drawing_number": "中文图号-01",
                        "author": "中文验收",
                    },
                )
                assert len(package["data"]["views"]) == 4, package
                assert package["data"]["overlap_check"]["overlaps_after"] == 0
                steps = {step["step"]: step for step in package["data"]["steps"]}
                assert steps["final_rebuild"]["status"] == "success"
                assert steps["verify_view_layout"]["status"] == "success"
                pdf = Path(package["data"]["pdf_path"])
                assert pdf.is_file() and pdf.stat().st_size > 0
                await call("close_model", {"save": False})
                await call("open_model", {"file_path": package["data"]["drawing_path"]})
                views = await call("list_drawing_views")
                assert len(views["views"]) == 4, views
                await call("check_drawing")
                print(
                    "PASS: Chinese names, paths, saved models, 12 views and drawing package",
                    flush=True,
                )
            finally:
                docs = (await call("list_open_documents")).get("documents", [])
                for doc in sorted(docs, key=lambda d: d.get("type") == "Part"):
                    path = doc.get("path")
                    owned_path = bool(
                        path and Path(path).resolve().is_relative_to(folder)
                    )
                    if doc["title"] not in baseline and (
                        owned_path or (not path and doc["title"] in owned_titles)
                    ):
                        await call("activate_document", {"title_or_path": doc["title"]})
                        await call("close_model", {"save": False})
    finally:
        (folder / "calls.json").write_text(
            json.dumps(transcript, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        await adapter.disconnect()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    asyncio.run(verify(parser.parse_args().output_dir.resolve()))
