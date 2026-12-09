"""Write the adjacent contest entry verbatim to the runner's output folder."""

from pathlib import Path
import os

def _write_entry(source: Path, output_dir: Path) -> None:
    """Create the destination and leave one world-readable, byte-exact entry."""
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_bytes(source.read_bytes())
    destination.chmod(0o644)


# Anchor the input beside this script, regardless of the launch directory.
script_dir = Path(__file__).resolve().parent
source = script_dir / "line.txt"
# Use the runner's configured folder, with its standard path as the fallback.
output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
_write_entry(source, output_dir)
