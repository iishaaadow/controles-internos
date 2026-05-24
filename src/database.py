"""
database.py — Inicialização e conexão com o banco de dados SQLite
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'controles.db')


def get_connection():
    """Retorna uma conexão com o banco de dados."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Resultados como dicionários
    return conn


def inicializar_banco():
    """Cria as tabelas se ainda não existirem."""
    conn = get_connection()
    cursor = conn.cursor()

    # Tabela de Riscos
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS riscos (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo      TEXT NOT NULL UNIQUE,
            descricao   TEXT NOT NULL,
            categoria   TEXT NOT NULL,
            probabilidade TEXT NOT NULL CHECK(probabilidade IN ('Baixa','Média','Alta')),
            impacto     TEXT NOT NULL CHECK(impacto IN ('Baixo','Médio','Alto')),
            nivel_risco TEXT NOT NULL,
            criado_em   TEXT DEFAULT (datetime('now','localtime'))
        )
    """)

    # Tabela de Controles
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS controles (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo          TEXT NOT NULL UNIQUE,
            descricao       TEXT NOT NULL,
            tipo            TEXT NOT NULL CHECK(tipo IN ('Preventivo','Detectivo','Corretivo')),
            frequencia      TEXT NOT NULL CHECK(frequencia IN ('Diário','Semanal','Mensal','Trimestral','Anual')),
            responsavel     TEXT NOT NULL,
            status          TEXT NOT NULL CHECK(status IN ('Ativo','Inativo','Em revisão')),
            risco_id        INTEGER NOT NULL,
            criado_em       TEXT DEFAULT (datetime('now','localtime')),
            FOREIGN KEY (risco_id) REFERENCES riscos(id)
        )
    """)

    # Tabela de Testes de Efetividade
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS testes (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            controle_id     INTEGER NOT NULL,
            data_teste      TEXT NOT NULL,
            resultado       TEXT NOT NULL CHECK(resultado IN ('Efetivo','Inefetivo','Parcialmente Efetivo')),
            observacoes     TEXT,
            testado_por     TEXT NOT NULL,
            criado_em       TEXT DEFAULT (datetime('now','localtime')),
            FOREIGN KEY (controle_id) REFERENCES controles(id)
        )
    """)

    conn.commit()
    conn.close()
    print("✅ Banco de dados inicializado com sucesso.")
