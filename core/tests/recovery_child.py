"""The crash-recovery child — what the kill -9 test executes.

Boots nothing (the fixture estate lives in the parent process). Creates the
worker with a short lease and a step delay, then executes the run the
parent created. The parent SIGKILLs this process mid-run; the recovery
command in the parent resumes the run from the journal.
"""

from __future__ import annotations

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from harch_core.orchestration.worker import Worker
from harch_core.storage.db import connect


STEP_DELAY = 0.9  # slow enough for the parent to catch the run mid-flight


def main() -> int:
    db_path, run_id = sys.argv[1], sys.argv[2]
    conn = connect(db_path)
    worker = Worker(
        conn, transport={"meridian.local": "127.0.0.1"},
        lease_ttl=3, step_delay=STEP_DELAY,
    )
    worker.execute(run_id)
    print(f"child: run {run_id} finished", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
