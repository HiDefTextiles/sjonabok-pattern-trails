"""Retrieve explicitly listed chart files into the local-only figures directory."""

import argparse
import csv
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlsplit


def fetch_chart(row, root):
    relative = Path(row["local_chart"])
    destination = root / relative
    source = row["chart_url"]
    source_parts = urlsplit(source)
    chart_directory = root / "figures" / "source"
    if (
        relative.parent != Path("figures/source")
        or destination.resolve().parent != chart_directory
        or source_parts.scheme != "https"
        or not source_parts.hostname
    ):
        raise ValueError(f"Invalid download entry for {row['pattern_id']}")
    if destination.is_file():
        print(f"Already present: {relative}")
        return

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as temporary:
        download = Path(temporary) / relative.name
        subprocess.run(
            [
                "curl", "--fail", "--silent", "--show-error", "--location",
                "--proto", "=https", "--proto-redir", "=https", "--max-time", "120",
                "--output", str(download), "--", source,
            ],
            check=True,
        )
        signatures = {".pdf": b"%PDF-", ".png": b"\x89PNG\r\n\x1a\n", ".jpg": b"\xff\xd8"}
        signature = signatures.get(destination.suffix.lower())
        with download.open("rb") as stream:
            if signature is None or stream.read(len(signature)) != signature:
                raise ValueError(f"Source did not return the expected file type for {relative}")
        download.replace(destination)
    print(f"Downloaded: {relative}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pattern_id", nargs="?")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    with (root / "data" / "patterns.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    selected = [
        row for row in rows
        if row["local_chart"] and (not args.pattern_id or row["pattern_id"] == args.pattern_id)
    ]
    if not selected:
        parser.error("No direct download listed. Use the catalog's source link.")

    failures = []
    for row in selected:
        try:
            fetch_chart(row, root)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            failures.append(row["pattern_id"])
            print(f"{row['pattern_id']}: {error}")
    if failures:
        parser.exit(1, "Could not retrieve: " + ", ".join(failures) + "\n")


if __name__ == "__main__":
    main()
