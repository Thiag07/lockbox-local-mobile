"""Verify the Linux CI build before offering the standalone APK for testing."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
APPLICATION_ID = "com.thiag07.lockboxfork.mobile"
APK = ROOT / "android/app/build/outputs/apk/release/app-release.apk"
SDK = Path(os.environ.get("ANDROID_HOME") or os.environ["ANDROID_SDK_ROOT"])
TOOLS = SDK / "build-tools/36.0.0"

subprocess.run([str(TOOLS / "apksigner"), "verify", "--verbose", str(APK)], check=True)
badging = subprocess.check_output(
    [str(TOOLS / "aapt"), "dump", "badging", str(APK)], text=True
)
if not badging.startswith(f"package: name='{APPLICATION_ID}' "):
    raise RuntimeError("Unexpected application ID; refusing to package an original-app update")
if "application-debuggable" in badging:
    raise RuntimeError("Expected a release APK, not a Metro-dependent development build")
with zipfile.ZipFile(APK) as archive:
    files = set(archive.namelist())
    if "assets/index.android.bundle" not in files:
        raise RuntimeError("The APK has no embedded JavaScript bundle")
    for architecture in ("arm64-v8a", "x86_64"):
        if f"lib/{architecture}/libreactnative.so" not in files:
            raise RuntimeError(f"Missing native libraries for {architecture}")

version = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
output = ROOT / "artifacts"
output.mkdir(exist_ok=True)
name = f"Lockbox-Fork-{version}-android-teste.apk"
destination = output / name
shutil.copy2(APK, destination)
digest = hashlib.sha256()
with destination.open("rb") as source:
    for chunk in iter(lambda: source.read(1024 * 1024), b""):
        digest.update(chunk)
(output / f"{name}.sha256").write_text(f"{digest.hexdigest()}  {name}\n", encoding="utf-8")
(output / "apk-info.txt").write_text(badging, encoding="utf-8")
shutil.copy2(ROOT / "docs/ANDROID-TESTE.txt", output / "LEIA-ME.txt")
print(f"Verified standalone APK: {destination.name}")
