from __future__ import annotations

import json

from sota_real_template import __version__
from sota_real_template.cli.main import collect_metrics, main
from sota_real_template.paths import data_dir, docs_dir, outputs_dir, repo_root
from sota_real_template.types import MethodResult


def test_version():
    assert __version__


def test_paths_point_into_repo():
    root = repo_root()
    assert (root / "README.md").is_file()
    assert data_dir().is_dir()
    assert docs_dir().is_dir()
    assert outputs_dir().is_dir()


def test_method_result_roundtrip():
    result = MethodResult(method="demo", dataset="tiny", metrics={"f1": 0.9}, notes="smoke")
    payload = result.to_dict()
    assert payload["metrics"]["f1"] == 0.9
    assert payload["notes"] == "smoke"


def test_collect_metrics(tmp_path):
    method = tmp_path / "demo"
    method.mkdir()
    (method / "metrics.json").write_text(json.dumps({"geometry_f1": 0.9}), encoding="utf-8")
    summary = collect_metrics(tmp_path)
    assert summary["methods"]["demo"]["geometry_f1"] == 0.9


def test_cli_info(capsys):
    assert main(["info"]) == 0
    assert "sota_real_template" in capsys.readouterr().out
