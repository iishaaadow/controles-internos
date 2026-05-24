# 🏛 Sistema de Controles Internos

Sistema de gerenciamento de riscos e controles internos desenvolvido em Python com banco de dados SQLite. Projeto criado para aplicar conceitos de Python e SQL em um contexto real de Governança Corporativa e Auditoria Interna.

---

## 📋 Sobre o Projeto

Este sistema permite cadastrar, monitorar e avaliar **riscos operacionais** e seus respectivos **controles mitigadores**, seguindo a lógica de matrizes de risco utilizadas em auditorias internas e frameworks como **COSO** e **ISO 31000**.

### Funcionalidades

- ✅ Cadastro e classificação de riscos com matriz de probabilidade × impacto
- 🛡 Cadastro de controles preventivos, detectivos e corretivos
- 🧪 Registro de testes de efetividade de controles
- 📊 Dashboard geral com visão consolidada
- 📈 Relatório de efetividade com barra visual por controle
- 🎨 Interface colorida no terminal com destaque por nível de risco

---

## 🗂 Estrutura do Projeto

```
controles-internos/
│
├── src/
│   ├── database.py      # Inicialização e conexão SQLite
│   ├── riscos.py        # CRUD de riscos + cálculo de nível
│   ├── controles.py     # CRUD de controles
│   ├── testes.py        # Registro de testes de efetividade
│   └── relatorios.py    # Relatórios e dashboard no terminal
│
├── data/                # Banco de dados SQLite (gerado automaticamente)
├── docs/                # Documentação adicional
├── main.py              # Menu interativo principal
├── seed.py              # Script para popular dados de exemplo
└── requirements.txt
```

---

## 🚀 Como Executar

**Pré-requisito:** Python 3.9 ou superior. Nenhuma instalação de pacotes necessária.

```bash
# 1. Clone o repositório
git clone https://github.com/iishaaadow/controles-internos.git
cd controles-internos

# 2. Popule o banco com dados de exemplo (opcional)
python seed.py

# 3. Execute o sistema
python main.py
```

---

## 🗃 Modelo de Dados

```
riscos
├── id, codigo, descricao, categoria
├── probabilidade (Baixa | Média | Alta)
├── impacto (Baixo | Médio | Alto)
└── nivel_risco (calculado automaticamente)

controles
├── id, codigo, descricao
├── tipo (Preventivo | Detectivo | Corretivo)
├── frequencia, responsavel, status
└── risco_id → riscos.id

testes
├── id, controle_id → controles.id
├── data_teste, resultado, observacoes
└── testado_por
```

### Matriz de Risco

|                | **Impacto Baixo** | **Impacto Médio** | **Impacto Alto** |
|---------------|:-----------------:|:-----------------:|:----------------:|
| **Prob. Alta**  | Médio             | Alto              | 🔴 Crítico       |
| **Prob. Média** | Baixo             | Médio             | Alto             |
| **Prob. Baixa** | Baixo             | Baixo             | Médio            |

---

## 📸 Screenshots

**Dashboard geral**
```
══════════════════════════════════════════════════
  🏛  SISTEMA DE CONTROLES INTERNOS
══════════════════════════════════════════════════

  DASHBOARD — VISÃO GERAL
  ──────────────────────────────────────────────
  📋 Total de Riscos:                5
    ⚠ Críticos:                     1
    ⚠ Altos:                        3
  🛡  Total de Controles:            5
     Inativos:                      1
  🧪 Testes realizados:             7
     Efetivos:                      4
```

**Relatório de efetividade**
```
  CTR-001      2          1           50.0% █████░░░░░
  CTR-002      2          2          100.0% ██████████
  CTR-003      1          0            0.0% ░░░░░░░░░░
```

---

## 🧠 Conceitos Aplicados

| Conceito | Aplicação no Projeto |
|----------|---------------------|
| `sqlite3` | Banco de dados relacional local |
| CRUD | Create, Read, Update, Delete em todas as entidades |
| `JOIN` SQL | Relacionamento entre riscos, controles e testes |
| Funções e módulos | Separação de responsabilidades em arquivos |
| F-strings | Formatação de relatórios no terminal |
| Dicionários | Mapeamento de opções e resultados |
| Tratamento de erros | `try/except` nas operações de banco |

---

## 🛣 Próximos Passos

- [ ] Exportar relatórios para PDF
- [ ] Interface web com Streamlit
- [ ] Integração com planilhas Excel
- [ ] Alertas para controles vencidos

---

## 👤 Autor

**Leo** — em transição de carreira para Dados e IA, com background em Auditoria e Governança Corporativa.

[![GitHub](https://img.shields.io/badge/GitHub-iishaaadow-181717?style=flat&logo=github)](https://github.com/iishaaadow)

---

## 📄 Licença

MIT License — sinta-se livre para usar e adaptar.
