import os
import sqlite3
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import app


def criar_banco(caminho):
    conexao = sqlite3.connect(caminho)
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conexao.executemany(
        "INSERT INTO usuarios (username, password) VALUES (?, ?)",
        [("admin", "S3nh@Forte"), ("fulano", "123456")],
    )
    conexao.commit()
    conexao.close()


CASOS = [
    ("login legítimo", "admin", "S3nh@Forte", True),
    ("senha incorreta", "admin", "errada", False),
    ("OR 1=1", "' OR 1=1 --", "qualquer", False),
    ("admin'--", "admin'--", "qualquer", False),
    ("OR '1'='1'", "' OR '1'='1' --", "qualquer", False),
    ("UNION SELECT", "' UNION SELECT 1 --", "qualquer", False),
    ("aspas em nome inexistente", "d'ois", "qualquer", False),
]


def main():
    falhas = 0
    with tempfile.TemporaryDirectory() as tmp:
        criar_banco(os.path.join(tmp, "banco_de_dados.db"))
        antigo = os.getcwd()
        os.chdir(tmp)
        try:
            for nome, usuario, senha, deve_permitir in CASOS:
                resultado = app.fazer_login(usuario, senha)
                permitiu = resultado == "Acesso Permitido!"
                ok = permitiu == deve_permitir
                if not ok:
                    falhas += 1
                print(f"{'OK' if ok else 'FALHOU'} | {nome:32} | resultado={resultado!r}")
        finally:
            os.chdir(antigo)

    print()
    if falhas:
        print(f"{falhas} caso(s) com resultado inesperado.")
        sys.exit(1)
    print("Todos os casos obtidos o esperado: SQL injection bloqueada.")


if __name__ == "__main__":
    main()