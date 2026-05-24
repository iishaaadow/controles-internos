"""
main.py — Menu interativo do sistema de controles internos
"""

from src.database import inicializar_banco
from src.riscos import adicionar_risco, listar_riscos, deletar_risco
from src.controles import adicionar_controle, listar_controles, atualizar_status
from src.testes import registrar_teste
from src.relatorios import relatorio_riscos, relatorio_controles, relatorio_efetividade, dashboard


def menu_principal():
    while True:
        print("\n" + "═" * 50)
        print("  🏛  SISTEMA DE CONTROLES INTERNOS")
        print("═" * 50)
        print("  1. Dashboard geral")
        print("  2. Gerenciar Riscos")
        print("  3. Gerenciar Controles")
        print("  4. Registrar Teste de Efetividade")
        print("  5. Relatório de Efetividade")
        print("  0. Sair")
        print("═" * 50)
        opcao = input("  Escolha: ").strip()

        if opcao == '1':
            dashboard()

        elif opcao == '2':
            menu_riscos()

        elif opcao == '3':
            menu_controles()

        elif opcao == '4':
            controles = listar_controles()
            if not controles:
                print("Nenhum controle cadastrado.")
                continue
            print("\nControles disponíveis:")
            for c in controles:
                print(f"  [{c['id']}] {c['codigo']} — {c['descricao'][:40]}")
            cid = int(input("ID do controle testado: "))
            data = input("Data do teste (AAAA-MM-DD): ")
            print("Resultado: 1-Efetivo  2-Inefetivo  3-Parcialmente Efetivo")
            res_map = {'1': 'Efetivo', '2': 'Inefetivo', '3': 'Parcialmente Efetivo'}
            resultado = res_map.get(input("Opção: "), 'Efetivo')
            testador = input("Seu nome: ")
            obs = input("Observações (Enter para pular): ")
            registrar_teste(cid, data, resultado, testador, obs)

        elif opcao == '5':
            relatorio_efetividade()

        elif opcao == '0':
            print("\n  Até logo! 👋\n")
            break
        else:
            print("  Opção inválida.")


def menu_riscos():
    while True:
        print("\n── RISCOS ──────────────────────────")
        print("  1. Listar riscos")
        print("  2. Adicionar risco")
        print("  3. Remover risco")
        print("  0. Voltar")
        opcao = input("  Escolha: ").strip()

        if opcao == '1':
            relatorio_riscos()
        elif opcao == '2':
            codigo = input("Código (ex: RSC-006): ")
            descricao = input("Descrição: ")
            categoria = input("Categoria: ")
            print("Probabilidade: 1-Baixa  2-Média  3-Alta")
            prob_map = {'1': 'Baixa', '2': 'Média', '3': 'Alta'}
            prob = prob_map.get(input("Opção: "), 'Média')
            print("Impacto: 1-Baixo  2-Médio  3-Alto")
            imp_map = {'1': 'Baixo', '2': 'Médio', '3': 'Alto'}
            imp = imp_map.get(input("Opção: "), 'Médio')
            adicionar_risco(codigo, descricao, categoria, prob, imp)
        elif opcao == '3':
            rid = int(input("ID do risco a remover: "))
            deletar_risco(rid)
        elif opcao == '0':
            break


def menu_controles():
    while True:
        print("\n── CONTROLES ───────────────────────")
        print("  1. Listar controles")
        print("  2. Adicionar controle")
        print("  3. Atualizar status")
        print("  0. Voltar")
        opcao = input("  Escolha: ").strip()

        if opcao == '1':
            relatorio_controles()
        elif opcao == '2':
            riscos = listar_riscos()
            print("\nRiscos cadastrados:")
            for r in riscos:
                print(f"  [{r['id']}] {r['codigo']} — {r['descricao'][:40]}")
            risco_id = int(input("ID do risco vinculado: "))
            codigo = input("Código (ex: CTR-006): ")
            descricao = input("Descrição: ")
            print("Tipo: 1-Preventivo  2-Detectivo  3-Corretivo")
            tipo_map = {'1': 'Preventivo', '2': 'Detectivo', '3': 'Corretivo'}
            tipo = tipo_map.get(input("Opção: "), 'Preventivo')
            print("Frequência: 1-Diário  2-Semanal  3-Mensal  4-Trimestral  5-Anual")
            freq_map = {'1': 'Diário', '2': 'Semanal', '3': 'Mensal', '4': 'Trimestral', '5': 'Anual'}
            freq = freq_map.get(input("Opção: "), 'Mensal')
            resp = input("Responsável: ")
            adicionar_controle(codigo, descricao, tipo, freq, resp, 'Ativo', risco_id)
        elif opcao == '3':
            cid = int(input("ID do controle: "))
            print("Novo status: 1-Ativo  2-Inativo  3-Em revisão")
            st_map = {'1': 'Ativo', '2': 'Inativo', '3': 'Em revisão'}
            status = st_map.get(input("Opção: "), 'Ativo')
            atualizar_status(cid, status)
        elif opcao == '0':
            break


if __name__ == '__main__':
    inicializar_banco()
    menu_principal()
