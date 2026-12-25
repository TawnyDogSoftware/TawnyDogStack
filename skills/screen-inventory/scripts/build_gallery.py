"""Build an offline gallery and coverage report from an inventory manifest."""
import argparse
import html
import json
import re
from collections import Counter
from pathlib import Path


def require_text(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing or invalid {field}")


def validate(data, root):
    for key in ("project", "revision", "scope"):
        require_text(data.get(key), key)
    if not isinstance(data.get("views"), list) or not data["views"]:
        raise ValueError("Expected a non-empty list of views")
    seen = set()
    for view in data["views"]:
        for key in ("id", "feature", "route", "state", "device", "orientation", "viewport", "status"):
            require_text(view.get(key), key)
        name = view["id"]
        if name in seen:
            raise ValueError(f"Duplicate ID: {name}")
        seen.add(name)
        for key in ("roles", "findings"):
            values = view.get(key, [])
            if not isinstance(values, list) or (key == "roles" and not values):
                raise ValueError(f"{name}: invalid {key}")
            for value in values:
                require_text(value, key)
        for key in ("steps", "reason"):
            if key in view:
                require_text(view[key], key)
        if view["status"] in ("inaccessible", "unreachable", "missing"):
            require_text(view.get("reason"), f"{name} reason")
            if "image" in view or "full" in view or view.get("findings"):
                raise ValueError(f"{name}: gaps cannot include images or visual findings")
            continue
        if view["status"] != "captured":
            raise ValueError(f"{name}: unknown status")
        require_text(view.get("steps"), f"{name} steps")
        for key in ("image", "full"):
            if key == "full" and key not in view:
                continue
            path = view.get(key)
            require_text(path, f"{name} {key}")
            if not re.fullmatch(r"screens/[A-Za-z0-9_./-]+\.(png|jpe?g|webp)", path, re.I):
                raise ValueError(f"{name}: expected a local screenshot in screens/")
            image = (root / path).resolve()
            if ".." in Path(path).parts or root not in image.parents or not image.is_file() or not image.stat().st_size:
                raise ValueError(f"{name}: missing, empty, or unsafe screenshot {path}")


def report(data):
    def clean(text):
        return re.sub(r"([\\`*_[\]#|])", r"\\\1", html.escape(" ".join(text.split())))

    counts = Counter(v["status"] for v in data["views"])
    yield f"# {clean(data['project'])} coverage"
    yield clean(data["revision"])
    yield clean(data["scope"])
    yield "Counts are per distinct view. Roles sharing one view count once."
    yield " · ".join(f"{count} {status}" for status, count in sorted(counts.items()))
    yield "## Gaps and capture limitations"
    gaps = [v for v in data["views"] if v.get("reason")]
    if not gaps:
        yield "No gaps recorded."
    for v in gaps:
        yield f"- **{clean(v['id'])}** ({v['status']}) — {clean(v['reason'])}"
    yield "## Observed UI problems"
    found = False
    for v in data["views"]:
        for finding in v.get("findings", []):
            found = True
            context = " · ".join([v["route"], v["state"], ", ".join(v["roles"]),
                                   v["device"], v["viewport"], v["orientation"]])
            yield f"- [{clean(v['id'])}]({v['image']}) — {clean(context)}. {clean(finding)} {clean(v['steps'])}"
    if not found:
        yield "No problems recorded during capture."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    root = parser.parse_args().inventory.resolve()
    data = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    validate(data, root)
    template = Path(__file__).resolve().parents[1] / "assets/gallery.html"
    # Embed JSON for file:// browsing without letting labels terminate the script.
    payload = json.dumps(data, allow_nan=False).replace("<", r"\u003c")
    gallery = template.read_text(encoding="utf-8").replace("__INVENTORY__", payload)
    for name, body in [("coverage.md", "\n\n".join(report(data)) + "\n"), ("index.html", gallery)]:
        target = root / name
        if target.is_symlink():
            raise ValueError(f"Refusing to replace symlink {target}")
        target.write_text(body, encoding="utf-8")


if __name__ == "__main__":
    main()
