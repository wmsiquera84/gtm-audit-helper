import json
import sys
from pathlib import Path


def audit_container(file_path: str) -> None:
    path = Path(file_path)
    if not path.exists():
        print(f"Error: File '{file_path}' not found.")
        sys.exit(1)

    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    container_version = data.get("containerVersion", {})
    container_info = container_version.get("container", {})
    public_id = container_info.get("publicId", "Unknown")

    tags = container_version.get("tag", [])
    triggers = container_version.get("trigger", [])
    variables = container_version.get("variable", [])

    paused_tags = [t.get("name", "Unnamed") for t in tags if t.get("paused")]
    html_tags = [t.get("name", "Unnamed") for t in tags if t.get("type") == "html"]

    print(f"=== GTM Container Audit ===")
    print(f"Container: {public_id}")
    print(f"Total Tags: {len(tags)} (Paused: {len(paused_tags)})")
    print(f"Total Triggers: {len(triggers)}")
    print(f"Total Variables: {len(variables)}")

    if paused_tags:
        print(f"\n[!] Paused Tags ({len(paused_tags)}):")
        for name in paused_tags:
            print(f"  - {name}")

    if html_tags:
        print(f"\n[!] Custom HTML Tags to Review ({len(html_tags)}):")
        for name in html_tags:
            print(f"  - {name}")

    print("\nAudit complete.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python audit_gtm.py <path-to-gtm-export.json>")
        sys.exit(1)
    audit_container(sys.argv[1])
