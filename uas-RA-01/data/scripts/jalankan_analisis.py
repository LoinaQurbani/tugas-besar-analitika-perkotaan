"""Jalankan pengolahan dan analisis dari notebook yang disertakan."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

if __name__ == "__main__":
    notebook_dir = Path(__file__).resolve().parents[2] / "notebook"
    notebook = nbformat.read(notebook_dir / "uas-RA-01-notebook.ipynb", as_version=4)
    NotebookClient(
        notebook, timeout=180, resources={"metadata": {"path": str(notebook_dir)}}
    ).execute()
    print("Data olahan dan grafik selesai dibuat.")
