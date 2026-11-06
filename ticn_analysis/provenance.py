"""Record the inputs, settings, and environment behind generated results."""

import hashlib
import json
import platform
import subprocess
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .io import ROOT


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_manifest(output: Path, inputs: list[Path], settings: dict) -> None:
    """Hash inputs and source even when Git metadata is unavailable."""
    packages: dict[str, str | None] = {}
    for name in ("numpy", "pandas", "matplotlib", "scipy", "seaborn"):
        try:
            packages[name] = version(name)
        except PackageNotFoundError:
            packages[name] = None
    revision, dirty = None, None
    try:
        revision = subprocess.check_output(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5,
        ).strip()
        dirty = bool(
            subprocess.check_output(
                ["git", "-C", str(ROOT), "status", "--porcelain"],
                stderr=subprocess.DEVNULL,
                text=True,
                timeout=5,
            ).strip()
        )
    except (OSError, subprocess.SubprocessError):
        pass
    source = sorted(Path(__file__).parent.glob("*.py"))
    manifest = dict(
        schema_version=1,
        python=platform.python_version(),
        packages=packages,
        git_revision=revision,
        git_dirty=dirty,
        settings=settings,
        inputs={str(p.resolve()): sha256(p) for p in sorted(inputs)},
        source_sha256={p.name: sha256(p) for p in source},
    )
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )
