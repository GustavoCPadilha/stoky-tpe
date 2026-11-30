import subprocess
def com(fn, actor, tela, links):
    s='''digraph C { rankdir=TB; nodesep=0.6; ranksep=0.7;
 node [fontname="Arial", fontsize=11, shape=box, style=filled, fillcolor="#f4f4f4"];
 edge [fontname="Arial", fontsize=10, arrowhead=none];
 ator [shape=none, image="ator.png", label="%s", labelloc=b, imagepos=tc, height=1.2, width=1.3, fixedsize=true, style=""];
''' % actor
    objs=set()
    for a,b,lab in links:
        for o in (a,b):
            if o!='ator' and o not in objs:
                objs.add(o); s+=f' "{o}" [label=<<u>{o}</u>>];\n'
        s+=f' "{a}" -> "{b}" [label="{lab}"];\n'
    s+='}\n'
    open(fn+'.dot','w').write(s)
    subprocess.run(['dot','-Tpng','-Gdpi=150',fn+'.dot','-o',fn+'.png'],check=True)

com('comunicacao-uc03','Atendente',':TelaSaida',[
 ('ator',':TelaSaida','1: confirmar(produto, qtd, motivo) →'),
 (':TelaSaida',':MovimentacaoController','1.1: registrarSaida(produtoId, qtd,\\nmotivo, saldoEsperado) →'),
 (':MovimentacaoController',':EstoqueService','1.1.1: registrarSaida(dados, usuario) →'),
 (':EstoqueService',':ProdutoRepository','1.1.1.1: buscarPorId(produtoId) →\\n1.1.1.4: salvar(p) →'),
 (':EstoqueService','p:Produto','1.1.1.2: baixar(qtd, saldoEsperado) →\\n1.1.1.6: estaComEstoqueBaixo() →'),
 (':EstoqueService','s:Saida','1.1.1.3: «create» criar(p, qtd,\\nmotivo, usuario, saldoApos) →'),
 (':EstoqueService',':MovimentacaoRepository','1.1.1.5: salvar(s) →'),
])
com('comunicacao-uc02','Dono do negócio',':TelaEntrada',[
 ('ator',':TelaEntrada','1: confirmar(produto, qtd, custo) →'),
 (':TelaEntrada',':MovimentacaoController','1.1: registrarEntrada(produtoId, qtd,\\ncustoUnitario, obs) →'),
 (':MovimentacaoController',':EstoqueService','1.1.1: registrarEntrada(dados, usuario) →'),
 (':EstoqueService',':ProdutoRepository','1.1.1.1: buscarPorId(produtoId) →\\n1.1.1.4: salvar(p) →'),
 (':EstoqueService','p:Produto','1.1.1.2: repor(qtd) →\\n1.1.1.6: estaComEstoqueBaixo() →'),
 (':EstoqueService','en:Entrada','1.1.1.3: «create» criar(p, qtd,\\ncustoUnitario, usuario, saldoApos) →'),
 (':EstoqueService',':MovimentacaoRepository','1.1.1.5: salvar(en) →'),
])
com('comunicacao-uc06','Dono do negócio',':TelaAjuste',[
 ('ator',':TelaAjuste','1: confirmar(qtdContada, motivo) →'),
 (':TelaAjuste',':MovimentacaoController','1.1: registrarAjuste(produtoId,\\nqtdContada, motivo) →'),
 (':MovimentacaoController',':EstoqueService','1.1.1: registrarAjuste(dados, usuario) →'),
 (':EstoqueService','u:Usuario','1.1.1.1: ehDono() →'),
 (':EstoqueService',':ProdutoRepository','1.1.1.2: buscarPorId(produtoId) →\\n1.1.1.5: salvar(p) →'),
 (':EstoqueService','p:Produto','1.1.1.3: ajustar(qtdContada) →\\n1.1.1.7: estaComEstoqueBaixo() →'),
 (':EstoqueService','aj:Ajuste','1.1.1.4: «create» criar(p, anterior,\\nqtdContada, motivo, usuario) →'),
 (':EstoqueService',':MovimentacaoRepository','1.1.1.6: salvar(aj) →'),
])
print('ok')
