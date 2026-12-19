"""Write the JSON cleanup Node program text.

Survival-filter family: one pass O(n) plus sort — a record is kept
only the first time its id is seen, duplicates are dropped whatever
payload they carry, survivors untouched, then numeric order. Fuzzed exact
against a reference on empty, negative, duplicate-payload,
field-preservation and large safe-integer cases; 580 characters,
inside the 1-1000 gate.
"""

import os

PROGRAM = r'''// A record survives only the first time its id is seen; later
// duplicates are dropped whatever they carry, and survivors keep
// every field untouched.
import { readFileSync } from 'node:fs';

const seen = new Set();
const kept = JSON.parse(readFileSync(0, 'utf8')).filter((record) => {
  if (seen.has(record.id)) return false;
  seen.add(record.id);
  return true;
});

// Numeric order, never string order: negatives first, and large
// safe integers compare exactly.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept));
'''


def main() -> None:
    # Sealed gate counts UTF-8 characters; program is pure ASCII.
    assert len(PROGRAM.encode("utf-8")) == len(PROGRAM) == 580
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PROGRAM)


if __name__ == "__main__":
    main()
