#!/usr/bin/env python3
"""Generate Flutter's standard runner projects and install Handy Compress bridges."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLATFORMS = ("android", "ios", "windows", "linux", "macos")


def run(command: list[str]) -> None:
    print("+", " ".join(command), flush=True)
    if os.name == "nt" and command and command[0] == "flutter":
        # flutter-action installs flutter.bat. CreateProcess invoked by
        # Python does not reliably resolve .bat shims with shell=False.
        subprocess.run(["cmd.exe", "/d", "/s", "/c", " ".join(f'"{p}"' if " " in p else p for p in command)], cwd=ROOT, check=True)
    else:
        subprocess.run(command, cwd=ROOT, check=True)


def copy_platforms() -> None:
    missing = [name for name in PLATFORMS if not (ROOT / name).exists()]
    if not missing:
        return
    with tempfile.TemporaryDirectory(prefix="handy-compress-flutter-") as temp:
        generated = Path(temp) / "template"
        run([
            "flutter", "create",
            "--platforms=" + ",".join(PLATFORMS),
            "--org=ru.handylab",
            "--project-name=handy_compress",
            str(generated),
        ])
        for name in missing:
            source = generated / name
            if source.exists():
                shutil.copytree(source, ROOT / name, dirs_exist_ok=True)


def patch_android() -> None:
    gradle = ROOT / "android/app/build.gradle.kts"
    if not gradle.exists():
        raise FileNotFoundError(f"Flutter did not generate {gradle}")
    content = gradle.read_text(encoding="utf-8")
    if "media3-transformer" not in content:
        marker = "dependencies {"
        if marker not in content:
            content += "\n\ndependencies {\n    implementation(\"androidx.media3:media3-transformer:1.11.1\")\n}\n"
        else:
            content = content.replace(
                marker,
                marker + "\n    implementation(\"androidx.media3:media3-transformer:1.11.1\")",
                1,
            )
    content = content.replace("compileSdk = flutter.compileSdkVersion", "compileSdk = 36")
    content = content.replace("minSdk = flutter.minSdkVersion", "minSdk = 23")
    gradle.write_text(content, encoding="utf-8")

    main_activity = ROOT / "android/app/src/main/kotlin/ru/handylab/handy_compress/MainActivity.kt"
    main_activity.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT / "platform/android/MainActivity.kt", main_activity)

    manifest = ROOT / "android/app/src/main/AndroidManifest.xml"
    if manifest.exists():
        text = manifest.read_text(encoding="utf-8")
        text = text.replace('android:label="handy_compress"', 'android:label="Handy Compress"')
        manifest.write_text(text, encoding="utf-8")


def patch_ios() -> None:
    app_delegate = ROOT / "ios/Runner/AppDelegate.swift"
    if not app_delegate.exists():
        raise FileNotFoundError(f"Flutter did not generate {app_delegate}")
    shutil.copy2(ROOT / "platform/ios/AppDelegate.swift", app_delegate)
    info = ROOT / "ios/Runner/Info.plist"
    if info.exists():
        text = info.read_text(encoding="utf-8")
        text = text.replace("<string>handy_compress</string>", "<string>Handy Compress</string>", 1)
        for key in ("UIFileSharingEnabled", "LSSupportsOpeningDocumentsInPlace"):
            if f"<key>{key}</key>" not in text:
                text = text.replace(
                    "</dict>",
                    f"    <key>{key}</key>\n    <true/>\n</dict>",
                    1,
                )
        info.write_text(text, encoding="utf-8")


def patch_macos() -> None:
    config = ROOT / "macos/Runner/Configs/AppInfo.xcconfig"
    if config.exists():
        text = config.read_text(encoding="utf-8")
        text = text.replace("PRODUCT_NAME = handy_compress", "PRODUCT_NAME = Handy Compress")
        config.write_text(text, encoding="utf-8")


def main() -> None:
    copy_platforms()
    patch_android()
    patch_ios()
    patch_macos()
    print("Handy Compress platform runners are ready.")


if __name__ == "__main__":
    main()
