"""Build a self-contained Windows x64 folder using the current Python environment."""
import importlib.metadata as metadata
import os
from pathlib import Path
import platform
import shutil
import sys
import sysconfig

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "ExamGenStudio-Windows"


def runtime_distributions():
    pending = ["fastapi", "uvicorn", "reportlab", "numpy"]
    found = {}
    while pending:
        name = pending.pop()
        key = canonicalize_name(name)
        if key in found:
            continue
        dist = metadata.distribution(name)
        found[key] = dist
        for text in dist.requires or []:
            req = Requirement(text)
            if req.marker is None or req.marker.evaluate({"extra": ""}):
                pending.append(req.name)
    return found


def main():
    if os.name != "nt" or platform.architecture()[0] != "64bit":
        raise SystemExit("Build requires 64-bit Windows.")
    if OUT.exists():
        raise SystemExit(f"Output already exists: {OUT}")
    base = Path(sys.base_prefix)
    site = Path(sysconfig.get_path("purelib")).resolve()
    dists = runtime_distributions()
    OUT.mkdir(parents=True)
    runtime = OUT / "runtime"
    runtime.mkdir()
    for path in base.iterdir():
        if path.is_file() and (path.suffix.lower() == ".dll" or path.name in ("python.exe", "LICENSE.txt")):
            shutil.copy2(path, runtime / path.name)
    ignore = shutil.ignore_patterns("__pycache__", "site-packages")
    for name in ("DLLs", "Lib"):
        shutil.copytree(base / name, runtime / name, ignore=ignore)
    dest_site = runtime / "Lib" / "site-packages"
    dest_site.mkdir()
    for dist in dists.values():
        for entry in dist.files or []:
            source = Path(dist.locate_file(entry)).resolve()
            try:
                relative = source.relative_to(site)
            except ValueError:
                continue
            if not source.is_file() or "__pycache__" in relative.parts or source.suffix == ".pyc":
                continue
            target = dest_site / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
    for name in ("backend", "frontend"):
        shutil.copytree(ROOT / name, OUT / name, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy2(ROOT / "launch.py", OUT / "launch.py")
    docs = OUT / "Tai_lieu"
    docs.mkdir()
    for name in ("slides_studio.html", "KichBan_1_nguoi_web_8765.md", "results.md"):
        shutil.copy2(ROOT / "docs" / name, docs / name)
    (OUT / "Start_ExamGen.cmd").write_text(
        '@echo off\ncd /d "%~dp0"\necho ExamGen Studio - http://127.0.0.1:8765/\n'
        'echo Keep this window open while using the app.\n'
        '"runtime\\python.exe" -E launch.py\n'
        'echo Application stopped.\npause\n',
        encoding="ascii",
    )
    (OUT / "HUONG_DAN.txt").write_text(
        "EXAMGEN STUDIO – WINDOWS 64-BIT\n\n"
        "1. Giải nén toàn bộ tệp ZIP vào một thư mục trên máy.\n"
        "2. Mở Start_ExamGen.cmd. Chờ trình duyệt mở trang ExamGen Studio.\n"
        "3. Nếu trình duyệt chưa mở, truy cập http://127.0.0.1:8765/\n"
        "4. Giữ cửa sổ lệnh mở trong lúc sử dụng. Đóng cửa sổ để dừng ứng dụng.\n\n"
        "Tài liệu và slide nằm trong thư mục Tai_lieu.\n"
        "Dữ liệu được tạo trong thư mục data khi chạy lần đầu.\n"
        "Bản này chạy cục bộ trên Windows 64-bit, không cần cài Python hay Internet.\n",
        encoding="utf-8-sig",
    )
    archive = shutil.make_archive(str(OUT), "zip", root_dir=OUT.parent, base_dir=OUT.name)
    print("Runtime packages:", ", ".join(sorted(dists)))
    print("Archive:", archive)


if __name__ == "__main__":
    main()
