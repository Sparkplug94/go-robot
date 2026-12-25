"""Install the pinned KataGo OpenCL executable, GTP config and models."""

import hashlib
import platform
import shutil
import tempfile
import tomllib
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]


def matches(path: Path, expected: str) -> bool:
    """Check a local file against its pinned SHA-256 digest."""
    if not path.is_file() or path.is_symlink():
        return False
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() == expected


def download(url: str, path: Path, expected: str) -> None:
    """Stream one artifact into staging and reject a mismatched download."""
    print(f"Downloading {url}", flush=True)
    request = Request(url, headers={"User-Agent": "go-robot/1.0 (+https://github.com/Sparkplug94/go-robot)"})
    with urlopen(request, timeout=60) as response, path.open("wb") as output:
        shutil.copyfileobj(response, output)
    if not matches(path, expected):
        raise ValueError(f"SHA-256 mismatch for {url}")


def install() -> None:
    """Stage missing or changed files and verify them before replacing local copies."""
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise SystemExit("The pinned KataGo build requires Linux x86-64.")

    with (ROOT / "pyproject.toml").open("rb") as project:
        config = tomllib.load(project)["tool"]["katago"]
    version = config["version"]
    dest = ROOT / ".katago"
    dest.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest) as staging:
        tmp = Path(staging)
        pending = []
        files = config["files"]
        missing = [name for name, digest in files.items() if not matches(dest / name, digest)]
        if missing:
            archive = tmp / "katago.zip"
            download(config["url"].format(version=version), archive, config["sha256"])
            with ZipFile(archive) as bundle:
                for name in missing:
                    path = tmp / name
                    with bundle.open(name) as source, path.open("wb") as output:
                        shutil.copyfileobj(source, output)
                    if not matches(path, files[name]):
                        raise ValueError(f"SHA-256 mismatch for {name} in {archive.name}")
                    pending.append(path)

        for name, model in config["models"].items():
            if not matches(dest / name, model["sha256"]):
                download(model["url"], tmp / name, model["sha256"])
                pending.append(tmp / name)

        for path in pending:
            path.replace(dest / path.name)
    (dest / "katago").chmod(0o755)
    print(f"KataGo {version} verified in {dest} ({len(pending)} files installed).")


if __name__ == "__main__":
    try:
        install()
    except (OSError, ValueError) as error:
        raise SystemExit(f"KataGo setup failed: {error}") from error
