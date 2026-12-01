"""Todo notebook do curso roda do zero, sem exceção nem warning.

Rodar:  pytest              (todos)
        pytest -k Aula_09   (só uma aula)
"""

from __future__ import annotations

from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parent.parent
NOTEBOOKS = sorted((RAIZ / "notebooks").glob("*.ipynb"))

# Primeira célula injetada: transforma qualquer warning do notebook em erro.
CELULA_WARNINGS = (
    "import warnings\n"
    "warnings.simplefilter('error')\n"
    "warnings.filterwarnings('default', module=r'(ipykernel|jupyter_client|zmq|tornado)')"
)


@pytest.mark.parametrize("caminho", NOTEBOOKS, ids=lambda p: p.stem)
def test_notebook_executa(caminho: Path) -> None:
    nb = nbformat.read(caminho, as_version=4)
    nb.cells.insert(0, nbformat.v4.new_code_cell(CELULA_WARNINGS))
    NotebookClient(nb, timeout=600, kernel_name="python3",
                   resources={"metadata": {"path": str(caminho.parent)}}).execute()
    for i, celula in enumerate(nb.cells):
        for saida in celula.get("outputs", []):
            if saida.get("output_type") == "stream" and saida.get("name") == "stderr":
                texto = saida.get("text", "")
                if "warn" in texto.lower() or "error" in texto.lower():
                    pytest.fail(f"{caminho.name}, célula {i}: saída em stderr:\n{texto}")


def test_nenhum_gabarito_publicado() -> None:
    assert NOTEBOOKS, "nenhum notebook encontrado"
    assert not any("gabarito" in p.stem for p in NOTEBOOKS)
