from pathlib import Path
import subprocess
import sys
import zipfile

root = Path(__file__).resolve().parent
with zipfile.ZipFile(root / "fisiostream-app.zip") as archive:
    archive.extractall(root / "app")
subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(root / "app/requirements.txt")])
