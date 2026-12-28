import subprocess
import sys


def test_app_imports_without_deprecation_warnings():
    # Guards against a dependency (e.g. fastapi -> opentelemetry._logs) warning at import time,
    # which breaks conftest loading under filterwarnings=error and every fresh CI install.
    result = subprocess.run(
        [sys.executable, "-W", "error::DeprecationWarning", "-c", "import app.main"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
