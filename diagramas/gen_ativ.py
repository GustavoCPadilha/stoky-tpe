import sys, subprocess
HEAD = '''digraph A {
 rankdir=TB; newrank=true; nodesep=0.45; ranksep=0.42; compound=true;
 node [fontname="Arial", fontsize=11, shape=box, style="rounded,filled", fillcolor="#f4f4f4", margin="0.15,0.06"];
 edge [fontname="Arial", fontsize=10, arrowsize=0.7];
'''
def lane(name, label, nodes):
    s = f' subgraph cluster_{name} {{ label="{label}"; fontname="Arial Bold"; fontsize=13; style=solid; color="#555555"; margin=16;\n'
    for n in nodes: s += '  ' + n + ';\n'
    return s + ' }\n'
INI='shape=circle, style=filled, fillcolor=black, label="", width=0.22, fixedsize=true'
FIM='shape=doublecircle, style=filled, fillcolor=black, label="", width=0.18, fixedsize=true'
DEC='shape=diamond, style=filled, fillcolor="#ffffff", label="", width=0.35, height=0.35, fixedsize=true'
def build(fn, l1, l2, nodes1, nodes2, edges, ranks):
    s = HEAD + lane('a', l1, nodes1) + lane('b', l2, nodes2)
    for e in edges: s += ' ' + e + ';\n'
    for r in ranks: s += ' {rank=same; ' + '; '.join(r) + '}\n'
    s += '}\n'
    open(fn + '.dot','w').write(s)
    subprocess.run(['dot','-Tpng','-Gdpi=150',fn+'.dot','-o',fn+'.png'],check=True)

# UC03 Registrar saída
build('atividades-uc03','Atendente','Sistema Stoky',
 [f'i [{INI}]','a1 [label="Pesquisar produto"]','a3 [label="Escolher produto"]','a5 [label="Informar quantidade\\ne motivo"]','a7 [label="Conferir resumo"]',f'd3 [{DEC}]',f'f2 [{FIM}]'],
 ['s1 [label="Listar produtos ativos\\ncom saldo"]',f'd1 [{DEC}]','s2 [label="Informar produto\\nnão encontrado"]','s4 [label="Mostrar saldo e pedir\\nquantidade e motivo"]','s6 [label="Validar quantidade\\ne saldo"]',f'd2 [{DEC}]','s6b [label="Informar erro e\\nsaldo disponível"]','s8 [label="Gravar saída e novo saldo\\nna mesma transação"]','s9 [label="Verificar estoque mínimo\\n(UC09)"]',f'd4 [{DEC}]','s10 [label="Mostrar alerta\\nde reposição"]',f'm1 [{DEC}]','s11 [label="Mostrar saldo\\natualizado"]',f'f1 [{FIM}]'],
 ['i->a1','a1->s1','s1->d1','d1->s2 [label="[não encontrado]"]','s2->a1 [constraint=false]','d1->a3 [xlabel="[encontrado]  "]','a3->s4','s4->a5','a5->s6','s6->d2',
  'd2->s6b [label="[qtd <= 0 ou\\nqtd > saldo]"]','s6b->a5 [constraint=false]','d2->a7 [label="[válido]"]','a7->d3','d3->f2 [label="[cancelar]"]','d3->s8 [label="[confirmar]"]',
  's8->s9','s9->d4','d4->s10 [label="[saldo <= mínimo]"]','d4->m1 [label="[saldo > mínimo]"]','s10->m1','m1->s11','s11->f1'],
 [['i','s1'] if False else ['a1','s1x'] ][0:0])

# UC02 Registrar entrada
build('atividades-uc02','Dono do negócio','Sistema Stoky',
 [f'i [{INI}]','a1 [label="Pesquisar produto"]','a2 [label="Cadastrar produto\\n(UC01 - extensão)"]','a3 [label="Escolher produto"]','a5 [label="Informar quantidade,\\ncusto e observação"]','a7 [label="Conferir resumo"]',f'd3 [{DEC}]',f'f2 [{FIM}]'],
 ['s1 [label="Listar produtos ativos\\ncom saldo"]',f'd1 [{DEC}]',f'm0 [{DEC}]','s4 [label="Mostrar saldo e pedir\\ndados da entrada"]','s6 [label="Validar quantidade"]',f'd2 [{DEC}]','s6b [label="Pedir quantidade\\nválida"]','s8 [label="Gravar entrada e novo saldo\\nna mesma transação"]','s9 [label="Verificar estoque mínimo\\n(UC09)"]','s11 [label="Mostrar saldo\\natualizado"]',f'f1 [{FIM}]'],
 ['i->a1','a1->s1','s1->d1','d1->a2 [label="[não cadastrado]"]','d1->a3 [xlabel="[encontrado]  "]','a2->m0','a3->m0','m0->s4','s4->a5','a5->s6','s6->d2',
  'd2->s6b [label="[qtd <= 0]"]','s6b->a5 [constraint=false]','d2->a7 [label="[qtd > 0]"]','a7->d3','d3->f2 [label="[cancelar]"]','d3->s8 [label="[confirmar]"]','s8->s9','s9->s11','s11->f1'],
 [['a2','a3']])

# UC06 Ajustar quantidade
build('atividades-uc06','Dono do negócio','Sistema Stoky',
 [f'i [{INI}]','a0 [label="Abrir ajuste\\nde estoque"]','a1 [label="Pesquisar e\\nescolher produto"]','a5 [label="Informar quantidade\\ncontada e motivo"]','a7 [label="Conferir diferença"]',f'd3 [{DEC}]',f'f2 [{FIM}]'],
 ['s0 [label="Verificar perfil\\ndo usuário"]',f'd0 [{DEC}]','s0b [label="Negar acesso"]','s4 [label="Mostrar quantidade\\nregistrada"]','s6 [label="Validar dados e\\ncalcular diferença"]',f'd2 [{DEC}]','s6b [label="Pedir correção"]','s6c [label="Informar que não\\nhá diferença"]',f'm9 [{DEC}]','s8 [label="Gravar ajuste e novo saldo\\nna mesma transação"]','s9 [label="Verificar estoque mínimo\\n(UC09)"]','s11 [label="Mostrar diferença e\\nsaldo atualizado"]',f'f1 [{FIM}]'],
 ['i->a0','a0->s0','s0->d0','d0->s0b [label="[atendente]"]','s0b->m9','d0->a1 [label="[dono]"]','a1->s4','s4->a5','a5->s6','s6->d2',
  'd2->s6b [label="[motivo vazio\\nou qtd < 0]"]','s6b->a5 [constraint=false]','d2->s6c [label="[diferença = 0]"]','s6c->m9','d2->a7 [label="[diferença != 0]"]','a7->d3',
  'd3->m9 [label="[cancelar]"]','m9->f2','d3->s8 [label="[confirmar]"]','s8->s9','s9->s11','s11->f1'],
 [])
print("ok")
