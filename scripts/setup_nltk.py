"""One-time setup: download the NLTK data LlamaIndex needs into a private folder."""
import os
import subprocess

import app  # noqa: F401  (sets NLTK_DATA)
import nltk

data_dir = os.environ["NLTK_DATA"]

# NLTK only trusts data that no other account can modify.
os.umask(0o077)
os.makedirs(data_dir, exist_ok=True)

for package in ("stopwords", "punkt_tab"):
    ok = nltk.download(package, download_dir=data_dir, quiet=True)
    print(f"{package}: {'ok' if ok else 'FAILED'}")

subprocess.run(["chmod", "-R", "go-w", data_dir], check=True)
print("NLTK data ready in", data_dir)
