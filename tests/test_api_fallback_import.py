"""Guard the Vercel/FastAPI top-level module import path.

The deployment entrypoint may import index as a top-level module rather than
as api.index. In that mode relative imports fail and the fallback imports
must expose every scanner model used by the API handlers.
"""
import subprocess
import sys
import unittest
from pathlib import Path


class RuntimeImportTests(unittest.TestCase):
    def test_top_level_index_import_exposes_scanner_review_model(self):
        root = Path(__file__).resolve().parents[1]
        code = (
            "import sys; "
            "sys.path.insert(0, 'api'); "
            "import index; "
            "assert hasattr(index, 'ScannerReview'), "
            "'fallback import omitted ScannerReview'"
        )
        subprocess.run([sys.executable, "-c", code], cwd=root, check=True)


if __name__ == "__main__":
    unittest.main()
