"""Emit the Node.js JSON cleanup program into /output/entry.txt.

The bounty judges the written program itself: it reads a JSON array of
records from stdin, keeps the first record per id, sorts survivors by
ascending numeric id (negatives handled numerically), and writes the
result to stdout with every field preserved.
"""

from pathlib import Path

PROGRAM = """'use strict';
// Keep the first record per id, sort survivors by ascending numeric id,
// preserve every field exactly as parsed.
let input = '';
process.stdin.setEncoding('utf8');
process.stdin.on('data', (chunk) => { input += chunk; });
process.stdin.on('end', () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const survivors = [...firstById.values()];
  survivors.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(survivors));
});
"""


def try_write(path: Path) -> bool:
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(PROGRAM, encoding="utf-8")
        return True
    except OSError:
        return False


if __name__ == "__main__":
    # The grader reads /output/entry.txt and may mount the repository
    # read-only, so every write is best-effort and none may fail the run.
    try_write(Path("/output/entry.txt"))
    try_write(Path("output/entry.txt"))
    try_write(Path(__file__).resolve().parent / "output" / "entry.txt")
    print(PROGRAM, end="")
