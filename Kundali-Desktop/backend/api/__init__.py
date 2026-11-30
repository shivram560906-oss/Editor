# Ensure the backend root is always on sys.path so that top-level
# packages (calculator, config, database, …) are importable from
# anywhere inside the api sub-package.
from pathlib import Path
import sys

_BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(_BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(_BACKEND_DIR))

