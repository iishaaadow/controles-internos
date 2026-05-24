"""
controles.py — Operações CRUD para a tabela de Controles
"""

from src.database import get_connection


def adicionar_controle(codigo, descricao, tipo, frequencia, responsavel, status, risco_id):
    conn = get_connection()
    try:
        conn.execute("""
            INSERT INTO controles (codigo, descricao, tipo, frequencia, responsavel, status, risco_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (codigo, descricao, tipo, frequencia, responsavel, status, risco_id))
        conn.commit()
        print(f"✅ Controle '{codigo}' adicionado.")
    except Exception as e:
        print(f"❌ Erro: {e}")
    finally:
        conn.close()


def listar_controles(risco_id=None, status=None):
    conn = get_connection()
    query = """
        SELECT c.*, r.codigo as risco_codigo, r.nivel_risco
        FROM controles c
        JOIN riscos r ON c.risco_id = r.id
        WHERE 1=1
    """
    params = []
    if risco_id:
        query += " AND c.risco_id = ?"
        params.append(risco_id)
    if status:
        query += " AND c.status = ?"
        params.append(status)
    query += " ORDER BY c.id"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def buscar_controle(controle_id):
    conn = get_connection()
    row = conn.execute("""
        SELECT c.*, r.codigo as risco_codigo, r.nivel_risco
        FROM controles c
        JOIN riscos r ON c.risco_id = r.id
        WHERE c.id = ?
    """, (controle_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def atualizar_status(controle_id, novo_status):
    conn = get_connection()
    conn.execute("UPDATE controles SET status = ? WHERE id = ?", (novo_status, controle_id))
    conn.commit()
    conn.close()
    print(f"✅ Status do controle {controle_id} atualizado para '{novo_status}'.")


def deletar_controle(controle_id):
    conn = get_connection()
    conn.execute("DELETE FROM controles WHERE id = ?", (controle_id,))
    conn.commit()
    conn.close()
    print(f"🗑️  Controle {controle_id} removido.")
