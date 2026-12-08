#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula (compressed, <=1000 chars).

Writes the reusable prompt formula to /output/entry.txt and prints it.
Standard library only, no network. Output is deterministic.
"""

import os
import sys

FORMULA = (
    "You are a staff engineer. Build [APP]: [PURPOSE] for [USERS]. "
    "Features: 1)[F1] 2)[F2] 3)[F3]. Out of scope: [X]. "
    "Stack: TypeScript strict, [FRAMEWORK], [PKG-MGR], [TEST-RUNNER].\n\n"
    "RULES: strict:true, noUncheckedIndexedAccess. "
    "No any/as/ts-ignore/eslint-disable. No TODO/stub/dead code. "
    "Validate all inputs at the boundary (Zod). Typed errors only, "
    "no empty catch. No console.log debug. At most [N] pinned deps. "
    "No secrets in code.\n\n"
    "TESTS: unit-test every pure fn incl. edge/invalid input. "
    "1 integration test per feature via real entry point. "
    "Every bug gets a failing test first. Target [90%] coverage.\n\n"
    "VERIFY, fix all: typecheck, lint (0 warnings), test, build, "
    "boot + exercise each feature as a user.\n\n"
    "PROOF: paste each gate's command+result, test count+coverage, "
    "5-line summary: built / left out / riskiest assumption. "
    "If a gate fails, say so plainly; never claim done.\n\n"
    "ADAPT: CLI: 1 smoke test, 80%. UI: keyboard + alt text. "
    "Team: PR listing gate results + riskiest assumption."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = FORMULA.strip() + "\n"
    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    sys.stdout.write(text)


if __name__ == "__main__":
    main()
