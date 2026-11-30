# Stoky — TPE de Engenharia de Software (2026/2)

Controle de estoque simples para microempreendedores.

**Equipe Stoky:** Gustavo Cigerza Padilha, João Victor Menegais da Silva e Kauane Vidor
**Curso:** Ciência da Computação · Turma BX · Unochapecó
**Professor:** Radamés Pereira · Componente 1030932

## O que tem aqui

| Pasta | Conteúdo |
|---|---|
| `docs/TPE_Engenharia_de_Software_Stoky.docx` | Documento do TPE preenchido no template da disciplina |
| `docs/Ficha_Aula_08_Equipe_Stoky.pdf` | Ficha da aula 08 (meta, backlog inicial, DoD, Kanban e XP) |
| `diagramas/` | Arquivos editáveis dos diagramas UML (Mermaid `.mmd` e Graphviz `.dot`) |
| `diagramas/png/` | Diagramas exportados em PNG |

## Diagramas

| Diagrama | Arquivo editável |
|---|---|
| Casos de uso | `diagramas/casos-de-uso.dot` |
| Classes de domínio | `diagramas/classes-dominio.mmd` |
| Atividades (UC02, UC03, UC06) | `diagramas/atividades-uc0X.dot` (gerados por `gen_ativ.py`) |
| DSS (UC02, UC03, UC06) | `diagramas/dss-uc0X.mmd` |
| Sequência de projeto (UC02, UC03, UC06) | `diagramas/seqproj-uc0X.mmd` |
| Comunicação (UC02, UC03, UC06) | `diagramas/comunicacao-uc0X.dot` (gerados por `gen_com.py`) |

### Como gerar as imagens

```bash
# Mermaid (npm i -g @mermaid-js/mermaid-cli)
mmdc -i diagramas/classes-dominio.mmd -o diagramas/png/classes-dominio.png -c diagramas/cfg.json -w 1600 -s 2 -b white
mmdc -i diagramas/seqproj-uc03.mmd -o diagramas/png/seqproj-uc03.png -c diagramas/cfg-seq.json -w 1600 -s 2 -b white

# Graphviz (rodar dentro de diagramas/, por causa do ator.png)
cd diagramas && dot -Tpng -Gdpi=150 casos-de-uso.dot -o png/casos-de-uso.png
```

## Versões

| Versão | Data | Descrição |
|---|---|---|
| v1.0 | 30/11/2026 | Entrega do TPE: requisitos, backlog, casos de uso, classes, atividades, sequência e comunicação |

## Uso de IA

O Claude (Anthropic) foi usado como apoio na redação de partes do documento e para gerar o código dos diagramas. A declaração completa está na seção 16 do documento.
