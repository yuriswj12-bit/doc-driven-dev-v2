"""Preview DDD records by default. Create missing files only with --apply."""
import argparse
from pathlib import Path

LEVELS = {
    "light": ["PROJECT.md"],
    "standard": ["AGENTS.md", "docs/PRODUCT.md", "docs/TECH.md", "docs/WORK.md"],
    "complex": ["AGENTS.md", "docs/PRD.md", "docs/CONSTRAINTS.md",
                "docs/UI_DESIGN.md", "docs/ARCHITECTURE.md",
                "docs/TASKS.md", "docs/STATUS.md"],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--level", choices=LEVELS, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = args.project.resolve()
    if not root.is_dir():
        parser.error("Select an existing project directory.")
    source = Path(__file__).resolve().parents[1] / "assets" / "templates.md"
    sections = source.read_text(encoding="utf-8").split("\n## ")[1:]
    templates = dict(section.split("\n", 1) for section in sections)
    plan = []
    for name in LEVELS[args.level]:
        path = root / name
        parent = path.parent
        if parent != root and (parent.is_symlink() or
                               (parent.exists() and not parent.is_dir()) or
                               parent.resolve() != parent):
            parser.error("Refusing redirected or invalid directory: " + str(parent))
        if path.is_symlink() or path.exists():
            print("KEEP", name)
        else:
            plan.append((path, templates[name].strip() + "\n"))
    for path, body in plan:
        if args.apply:
            path.parent.mkdir(exist_ok=True)
            with path.open("x", encoding="utf-8") as output:
                output.write(body)
        print("CREATED" if args.apply else "WOULD CREATE", path.relative_to(root))


if __name__ == "__main__":
    main()
