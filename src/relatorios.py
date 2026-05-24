"""
relatorios.py — Exibição de relatórios no terminal
"""

from src.riscos import listar_riscos
from src.controles import listar_controles
from src.testes import resumo_efetividade, listar_testes

CORES = {
    'Crítico':  '\033[91m',  # Vermelho
    'Alto':     '\033[93m',  # Amarelo
    'Médio':    '\033[94m',  # Azul
    'Baixo':    '\033[92m',  # Verde
    'reset':    '\033[0m',
    'bold':     '\033[1m',
    'header':   '\033[95m',
}


def cor(texto, nivel):
    c = CORES.get(nivel, '')
    return f"{c}{texto}{CORES['reset']}"


def separador(char='─', largura=70):
    print(char * largura)


def relatorio_riscos():
    print(f"\n{CORES['bold']}{CORES['header']}{'━'*70}")
    print("  RELATÓRIO DE RISCOS")
    print(f"{'━'*70}{CORES['reset']}")

    riscos = listar_riscos()
    if not riscos:
        print("  Nenhum risco cadastrado.")
        return

    print(f"  {'ID':<5} {'Código':<12} {'Categoria':<18} {'Prob.':<10} {'Impacto':<10} {'Nível'}")
    separador()
    for r in riscos:
        nivel = r['nivel_risco']
        linha = f"  {r['id']:<5} {r['codigo']:<12} {r['categoria']:<18} {r['probabilidade']:<10} {r['impacto']:<10} {nivel}"
        print(cor(linha, nivel))
    separador()
    print(f"  Total: {len(riscos)} riscos\n")


def relatorio_controles():
    print(f"\n{CORES['bold']}{CORES['header']}{'━'*70}")
    print("  RELATÓRIO DE CONTROLES")
    print(f"{'━'*70}{CORES['reset']}")

    controles = listar_controles()
    if not controles:
        print("  Nenhum controle cadastrado.")
        return

    print(f"  {'ID':<5} {'Código':<12} {'Tipo':<14} {'Freq.':<14} {'Status':<15} {'Risco'}")
    separador()
    for c in controles:
        status_cor = '\033[92m' if c['status'] == 'Ativo' else '\033[91m'
        print(f"  {c['id']:<5} {c['codigo']:<12} {c['tipo']:<14} {c['frequencia']:<14} "
              f"{status_cor}{c['status']:<15}{CORES['reset']} {c['risco_codigo']} ({c['nivel_risco']})")
    separador()
    print(f"  Total: {len(controles)} controles\n")


def relatorio_efetividade():
    print(f"\n{CORES['bold']}{CORES['header']}{'━'*70}")
    print("  RELATÓRIO DE EFETIVIDADE DOS CONTROLES")
    print(f"{'━'*70}{CORES['reset']}")

    dados = resumo_efetividade()
    if not dados:
        print("  Nenhum dado de teste disponível.")
        return

    print(f"  {'Código':<12} {'Testes':<10} {'Efetivos':<12} {'Taxa de Efetividade'}")
    separador()
    for d in dados:
        taxa = d['taxa_efetividade'] or 0
        if taxa >= 80:
            cor_taxa = '\033[92m'
        elif taxa >= 50:
            cor_taxa = '\033[93m'
        else:
            cor_taxa = '\033[91m'
        barra = '█' * int(taxa / 10) + '░' * (10 - int(taxa / 10))
        print(f"  {d['codigo']:<12} {d['total_testes']:<10} {d['efetivos']:<12} "
              f"{cor_taxa}{taxa:>5.1f}% {barra}{CORES['reset']}")
    separador()
    print()


def dashboard():
    riscos = listar_riscos()
    controles = listar_controles()
    testes = listar_testes()

    criticos = sum(1 for r in riscos if r['nivel_risco'] == 'Crítico')
    altos     = sum(1 for r in riscos if r['nivel_risco'] == 'Alto')
    inativos  = sum(1 for c in controles if c['status'] == 'Inativo')
    efetivos  = sum(1 for t in testes if t['resultado'] == 'Efetivo')

    print(f"\n{CORES['bold']}{CORES['header']}{'━'*70}")
    print("  DASHBOARD — VISÃO GERAL")
    print(f"{'━'*70}{CORES['reset']}")
    print(f"\n  {'📋 Total de Riscos:':<35} {len(riscos)}")
    print(f"  {cor('  ⚠ Críticos:', 'Crítico'):<44} {cor(str(criticos), 'Crítico')}")
    print(f"  {cor('  ⚠ Altos:', 'Alto'):<44} {cor(str(altos), 'Alto')}")
    print(f"  {'🛡  Total de Controles:':<35} {len(controles)}")
    print(f"  {'   Inativos:':<35} {inativos}")
    print(f"  {'🧪 Testes realizados:':<35} {len(testes)}")
    print(f"  {'   Efetivos:':<35} {efetivos}")
    separador()
    print()
