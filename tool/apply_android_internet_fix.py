#!/usr/bin/env python3
"""Apply Android permissions and app label for Rita Supermarket Flutter project.

Safe to run more than once. Used after `flutter create --platforms=android .`.
"""
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "android" / "app" / "src" / "main" / "AndroidManifest.xml"
NETWORK_XML = ROOT / "android" / "app" / "src" / "main" / "res" / "xml" / "network_security_config.xml"
ICON_SOURCE_DIR = ROOT / "assets" / "android_icons"
RES_DIR = ROOT / "android" / "app" / "src" / "main" / "res"

APP_LABEL = "سوبر ماركت ريتا"

PERMISSIONS = [
    '<uses-permission android:name="android.permission.INTERNET" />',
    '<uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />',
    '<uses-permission android:name="android.permission.CAMERA" />',
]

FEATURES = [
    '<uses-feature android:name="android.hardware.camera" android:required="false" />',
]

NETWORK_CONFIG = """<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <!-- يسمح بالاتصال عبر HTTP عند الربط مع جهاز/سيرفر محلي مثل Python أو المتصفح. -->
    <base-config cleartextTrafficPermitted="true">
        <trust-anchors>
            <certificates src="system" />
        </trust-anchors>
    </base-config>
</network-security-config>
"""


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    sys.exit(1)


def ensure_manifest_children(text: str) -> str:
    required = PERMISSIONS + FEATURES
    missing = [p for p in required if p not in text]
    if not missing:
        return text

    manifest_match = re.search(r"<manifest\b[^>]*>", text)
    if not manifest_match:
        fail("AndroidManifest.xml does not contain a <manifest> tag")

    insertion = "\n" + "\n".join(f"    {item}" for item in missing)
    return text[: manifest_match.end()] + insertion + text[manifest_match.end():]


def set_or_add_attr(tag: str, name: str, value: str) -> str:
    pattern = rf'{re.escape(name)}="[^"]*"'
    replacement = f'{name}="{value}"'
    if re.search(pattern, tag):
        return re.sub(pattern, replacement, tag, count=1)
    return tag[:-1] + f'\n        {replacement}>'


def ensure_application_attrs(text: str) -> str:
    app_match = re.search(r"<application\b([^>]*)>", text)
    if not app_match:
        fail("AndroidManifest.xml does not contain an <application> tag")

    original_tag = app_match.group(0)
    new_tag = original_tag
    new_tag = set_or_add_attr(new_tag, "android:label", APP_LABEL)
    new_tag = set_or_add_attr(new_tag, "android:usesCleartextTraffic", "true")
    new_tag = set_or_add_attr(new_tag, "android:networkSecurityConfig", "@xml/network_security_config")

    return text.replace(original_tag, new_tag, 1)


def apply_launcher_icons() -> None:
    if not ICON_SOURCE_DIR.exists():
        return
    for icon in ICON_SOURCE_DIR.glob("mipmap-*/ic_launcher.png"):
        target = RES_DIR / icon.parent.name / "ic_launcher.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(icon, target)


def main() -> None:
    if not MANIFEST.exists():
        fail(f"Manifest not found: {MANIFEST}. Run `flutter create --platforms=android .` first.")

    text = MANIFEST.read_text(encoding="utf-8")
    text = ensure_manifest_children(text)
    text = ensure_application_attrs(text)
    MANIFEST.write_text(text, encoding="utf-8")

    NETWORK_XML.parent.mkdir(parents=True, exist_ok=True)
    NETWORK_XML.write_text(NETWORK_CONFIG, encoding="utf-8")
    apply_launcher_icons()

    print("Android Rita Supermarket permissions applied successfully:")
    print(f"- {MANIFEST.relative_to(ROOT)}")
    print(f"- {NETWORK_XML.relative_to(ROOT)}")
    if ICON_SOURCE_DIR.exists():
        print("- launcher icons copied from assets/android_icons")


if __name__ == "__main__":
    main()
