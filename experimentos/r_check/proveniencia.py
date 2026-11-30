"""Verifica se uma saída do r3PG foi gerada com a tabela de parâmetros vigente."""
import hashlib
from pathlib import Path

import pandas as pd


def parametros_md5(path):
    return hashlib.md5(Path(path).read_bytes()).hexdigest()


def referencia_atual(referencia, arquivo_parametros):
    if "parametros_md5" not in referencia:
        return False
    hashes = referencia["parametros_md5"].dropna().astype(str).unique()
    return len(hashes) == 1 and hashes[0] == parametros_md5(arquivo_parametros)
