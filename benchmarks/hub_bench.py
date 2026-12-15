"""Emit integrated benchmark snapshot JSON."""

import json

from ai_eng_hub import run_suite_simulation


if __name__ == "__main__":
    print(json.dumps(run_suite_simulation().to_dict()))
