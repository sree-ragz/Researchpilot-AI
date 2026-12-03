import os
from pathlib import Path

# LlamaIndex's sentence splitter needs NLTK data. NLTK refuses the copy bundled
# inside .venv (uv installs it as shared, group-writable hardlinks), so keep it in
# a private folder instead. Run `uv run python -m scripts.setup_nltk` once to fill it.
os.environ.setdefault("NLTK_DATA", str(Path.home() / "nltk_data"))
