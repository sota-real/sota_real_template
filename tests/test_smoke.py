from __future__ import annotations

import json

from sota_real_template import __version__
from sota_real_template.cli.main import main
from sota_real_template.paths import (
    data_dir,
    docs_dir,
    method_outputs_dir,
    method_results_dir,
    method_weights_dir,
    methods_dir,
    repo_root,
)
from sota_real_template.registry import collect_metrics, list_methods
from sota_real_template.types import MethodResult


def test_version():
    assert __version__


def test_paths_point_into_repo():
    root = repo_root()
    assert (root / "README.md").is_file()
    assert data_dir().is_dir()
    assert docs_dir().is_dir()
    assert methods_dir().is_dir()
    assert (methods_dir() / "_template" / "method.json").is_file()


def test_method_path_helpers():
    name = "demo_method"
    assert method_outputs_dir(name) == methods_dir() / name / "outputs"
    assert method_weights_dir(name) == methods_dir() / name / "weights"
    assert method_results_dir(name) == methods_dir() / name / "results"


def test_method_result_roundtrip():
    result = MethodResult(method="demo", dataset="tiny", metrics={"f1": 0.9}, notes="smoke")
    payload = result.to_dict()
    assert payload["metrics"]["f1"] == 0.9
    assert payload["notes"] == "smoke"


def test_collect_metrics(tmp_path):
    method = tmp_path / "demo_method"
    (method / "results").mkdir(parents=True)
    (method / "method.json").write_text(
        json.dumps({"name": "demo_method", "display_name": "Demo", "status": "candidate", "license": "MIT"}),
        encoding="utf-8",
    )
    (method / "adapter.py").write_text("def run():\n    return None\n", encoding="utf-8")
    (method / "results" / "metrics.json").write_text(json.dumps({"geometry_f1": 0.9}), encoding="utf-8")
    summary = collect_metrics(tmp_path)
    assert summary["demo_method"]["geometry_f1"] == 0.9
    assert [m.name for m in list_methods(tmp_path)] == ["demo_method"]


def test_cli_info(capsys):
    assert main(["info"]) == 0
    assert "sota_real_template" in capsys.readouterr().out
