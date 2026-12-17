import os

PROGRAM = """// JSON cleanup: first record per id wins, then ascending numeric id.
const { readFileSync } = require("node:fs");

// Read all of stdin (fd 0) and parse it; the input is always a valid
// JSON array, possibly empty.
const records = JSON.parse(readFileSync(0, "utf8"));

// One pass: index by id, but never overwrite, so the first record for
// each id survives whole, with every field intact.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare ids as numbers, not strings or by subtraction, so negatives
// and large safe integers order exactly.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Exactly one JSON array on stdout, nothing else; [] when input is [].
process.stdout.write(JSON.stringify(survivors));
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
