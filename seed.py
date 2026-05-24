"""
seed.py — Popula o banco com dados de exemplo para demonstração
"""

from src.database import inicializar_banco
from src.riscos import adicionar_risco
from src.controles import adicionar_controle
from src.testes import registrar_teste

def seed():
    inicializar_banco()
    print("\n🌱 Populando banco de dados com dados de exemplo...\n")

    # Riscos
    adicionar_risco('RSC-001', 'Acesso indevido a sistemas críticos',
                    'Tecnologia', 'Alta', 'Alto')
    adicionar_risco('RSC-002', 'Fraude em pagamentos a fornecedores',
                    'Financeiro', 'Média', 'Alto')
    adicionar_risco('RSC-003', 'Erro no cálculo de provisões contábeis',
                    'Contábil', 'Baixa', 'Alto')
    adicionar_risco('RSC-004', 'Vazamento de dados de clientes',
                    'Privacidade', 'Média', 'Alto')
    adicionar_risco('RSC-005', 'Falha no processo de conciliação bancária',
                    'Financeiro', 'Baixa', 'Médio')

    print()

    # Controles
    adicionar_controle('CTR-001', 'Revisão mensal de perfis de acesso',
                       'Detectivo', 'Mensal', 'Gestor de TI', 'Ativo', 1)
    adicionar_controle('CTR-002', 'Dupla aprovação em pagamentos acima de R$10k',
                       'Preventivo', 'Diário', 'Diretor Financeiro', 'Ativo', 2)
    adicionar_controle('CTR-003', 'Conciliação automática de provisões',
                       'Detectivo', 'Mensal', 'Controller', 'Ativo', 3)
    adicionar_controle('CTR-004', 'Monitoramento de logs de acesso a dados pessoais',
                       'Detectivo', 'Semanal', 'DPO', 'Ativo', 4)
    adicionar_controle('CTR-005', 'Conciliação bancária diária automatizada',
                       'Preventivo', 'Diário', 'Analista Financeiro', 'Inativo', 5)

    print()

    # Testes
    registrar_teste(1, '2026-03-01', 'Efetivo', 'Leo',
                    'Perfis revisados sem inconsistências.')
    registrar_teste(1, '2026-04-01', 'Parcialmente Efetivo', 'Leo',
                    '2 acessos expirados não foram revogados.')
    registrar_teste(2, '2026-03-15', 'Efetivo', 'Leo',
                    'Dupla aprovação funcionando corretamente.')
    registrar_teste(2, '2026-04-15', 'Efetivo', 'Leo',
                    'Nenhuma exceção identificada.')
    registrar_teste(3, '2026-03-31', 'Inefetivo', 'Leo',
                    'Divergência de R$45k não identificada pelo controle.')
    registrar_teste(4, '2026-04-07', 'Efetivo', 'Leo',
                    'Logs completos e sem acessos não autorizados.')
    registrar_teste(5, '2026-03-20', 'Inefetivo', 'Leo',
                    'Controle inativo — conciliação não foi executada.')

    print("\n✅ Seed concluído! Execute 'python main.py' para ver os relatórios.\n")

if __name__ == '__main__':
    seed()
