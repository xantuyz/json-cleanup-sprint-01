import os

ENTRY = """// Read all of stdin, then parse it once as JSON.
const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
const records = JSON.parse(Buffer.concat(chunks).toString("utf8"));

// One pass: index by id, keeping the first record seen for each id.
// Later duplicates are dropped, whatever data they carry. Survivors
// are the original objects, so every field is preserved untouched.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Sort only the survivors, by numeric id ascending. Comparing with
// < and > instead of subtracting keeps the order exact for negative
// ids and for ids near the safe-integer limits.
const survivors = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(survivors) + "\\n");
"""


def main() -> None:
    # The gate accepts 1 to 1000 characters; fail loudly if an edit
    # to ENTRY ever pushes the program past that limit.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry text is {len(ENTRY)} characters, limit is 1000")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
