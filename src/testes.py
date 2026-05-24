"""
testes.py — Registro e consulta de testes de efetividade de controles
"""

from src.database import get_connection


def registrar_teste(controle_id, data_teste, resultado, testado_por, observacoes=''):
    conn = get_connection()
    try:
        conn.execute("""
            INSERT INTO testes (controle_id, data_teste, resultado, testado_por, observacoes)
            VALUES (?, ?, ?, ?, ?)
        """, (controle_id, data_teste, resultado, testado_por, observacoes))
        conn.commit()
        print(f"✅ Teste registrado para controle {controle_id} — Resultado: {resultado}")
    except Exception as e:
        print(f"❌ Erro: {e}")
    finally:
        conn.close()


def listar_testes(controle_id=None, resultado=None):
    conn = get_connection()
    query = """
        SELECT t.*, c.codigo as controle_codigo
        FROM testes t
        JOIN controles c ON t.controle_id = c.id
        WHERE 1=1
    """
    params = []
    if controle_id:
        query += " AND t.controle_id = ?"
        params.append(controle_id)
    if resultado:
        query += " AND t.resultado = ?"
        params.append(resultado)
    query += " ORDER BY t.data_teste DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def resumo_efetividade():
    """Retorna taxa de efetividade por controle."""
    conn = get_connection()
    rows = conn.execute("""
        SELECT
            c.codigo,
            c.descricao,
            COUNT(t.id) as total_testes,
            SUM(CASE WHEN t.resultado = 'Efetivo' THEN 1 ELSE 0 END) as efetivos,
            ROUND(
                100.0 * SUM(CASE WHEN t.resultado = 'Efetivo' THEN 1 ELSE 0 END) / COUNT(t.id), 1
            ) as taxa_efetividade
        FROM controles c
        LEFT JOIN testes t ON t.controle_id = c.id
        GROUP BY c.id
        ORDER BY taxa_efetividade ASC
    """).fetchall()
    conn.close()
    return [dict(r) for r in rows]
