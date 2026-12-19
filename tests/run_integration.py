"""Use the server's live API tests with the component from this repository."""

from io import BytesIO
from pathlib import Path
import json
import runpy
import sys
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "stashbook"


def build_zip():
    """Produce a manual installation archive rooted at custom_components."""
    output = BytesIO()
    with ZipFile(output, "w", ZIP_DEFLATED) as bundle:
        for pattern in ("*.py", "manifest.json", "translations/*.json", "brand/*.png"):
            for path in sorted(COMPONENT.glob(pattern)):
                bundle.write(path, path.relative_to(ROOT))
        bundle.write(ROOT / "LICENSE", "custom_components/stashbook/LICENSE")
    output.seek(0)
    return output


if __name__ == "__main__":
    if sys.argv[1:] == ["--zip"]:
        version = json.loads((COMPONENT / "manifest.json").read_text())["version"]
        target = ROOT / "dist" / f"stashbook-home-assistant-v{version}.zip"
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(build_zip().getvalue())
        print(target)
    else:
        server = Path(sys.argv.pop(1)).resolve()
        sys.path.insert(0, str(server))
        import maintenance

        # The upstream test loads only the extracted ZIP in a clean HA directory.
        maintenance.home_assistant_zip = build_zip
        runpy.run_module("tests.home_assistant.integration", run_name="__main__", alter_sys=True)
