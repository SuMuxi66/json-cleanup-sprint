import os

SOURCE = """// Node.js 22, standard library only.
// One pass keeps the first record per id; records are never copied or
// rebuilt, so every field survives exactly as parsed.
const fs = require('node:fs');

const records = JSON.parse(fs.readFileSync(0, 'utf8'));
const firstById = new Map();

for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Compare, don't subtract: ids are safe integers, but a difference of two
// of them need not be. Negatives sort before zero, as numbers should.
const kept = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(kept));
"""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SOURCE)

if __name__ == "__main__":
    main()
