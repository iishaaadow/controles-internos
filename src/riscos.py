"""
riscos.py — Operações CRUD para a tabela de Riscos
"""

from src.database import get_connection


MATRIZ_RISCO = {
    ('Baixa', 'Baixo'):  'Baixo',
    ('Baixa', 'Médio'):  'Baixo',
    ('Baixa', 'Alto'):   'Médio',
    ('Média', 'Baixo'):  'Baixo',
    ('Média', 'Médio'):  'Médio',
    ('Média', 'Alto'):   'Alto',
    ('Alta',  'Baixo'):  'Médio',
    ('Alta',  'Médio'):  'Alto',
    ('Alta',  'Alto'):   'Crítico',
}


def calcular_nivel(probabilidade: str, impacto: str) -> str:
    return MATRIZ_RISCO.get((probabilidade, impacto), 'Indefinido')


def adicionar_risco(codigo, descricao, categoria, probabilidade, impacto):
    nivel = calcular_nivel(probabilidade, impacto)
    conn = get_connection()
    try:
        conn.execute("""
            INSERT INTO riscos (codigo, descricao, categoria, probabilidade, impacto, nivel_risco)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (codigo, descricao, categoria, probabilidade, impacto, nivel))
        conn.commit()
        print(f"✅ Risco '{codigo}' adicionado — Nível: {nivel}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    finally:
        conn.close()


def listar_riscos(filtro_nivel=None):
    conn = get_connection()
    if filtro_nivel:
        rows = conn.execute(
            "SELECT * FROM riscos WHERE nivel_risco = ? ORDER BY id",
            (filtro_nivel,)
        ).fetchall()
    else:
        rows = conn.execute("SELECT * FROM riscos ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


def buscar_risco(risco_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM riscos WHERE id = ?", (risco_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def atualizar_risco(risco_id, **campos):
    if not campos:
        return
    # Recalcula nível se probabilidade ou impacto mudarem
    conn = get_connection()
    atual = conn.execute("SELECT * FROM riscos WHERE id = ?", (risco_id,)).fetchone()
    if not atual:
        print("❌ Risco não encontrado.")
        conn.close()
        return
    prob = campos.get('probabilidade', atual['probabilidade'])
    imp  = campos.get('impacto', atual['impacto'])
    campos['nivel_risco'] = calcular_nivel(prob, imp)

    sets = ', '.join(f"{k} = ?" for k in campos)
    vals = list(campos.values()) + [risco_id]
    conn.execute(f"UPDATE riscos SET {sets} WHERE id = ?", vals)
    conn.commit()
    conn.close()
    print(f"✅ Risco {risco_id} atualizado.")


def deletar_risco(risco_id):
    conn = get_connection()
    conn.execute("DELETE FROM riscos WHERE id = ?", (risco_id,))
    conn.commit()
    conn.close()
    print(f"🗑️  Risco {risco_id} removido.")
