import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

project = "Double-Slit Explorer"
author = "Maxim Dragusciuc"
release = "1.0.0"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]

autodoc_default_options = {
    "members": True,
    "private-members": True,
    "special-members": "__init__",
    "member-order": "bysource",
}

html_theme = "alabaster"