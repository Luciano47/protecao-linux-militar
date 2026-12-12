#!/usr/bin/env python3
"""Protecao robusta do SEU Linux (defensiva, somente leitura):
placar, alertas e recomendacoes. Teste de prova embutido."""
import sys
def avaliar(a):
    pontos=100; alertas=[]
    if a.get("shadow_modo") not in (None,"600","640","000"):
        pontos-=25; alertas.append("/etc/shadow aberto: ajuste para 600/640")
    if [n for n in a.get("uid_zero",[]) if n!="root"]:
        pontos-=30; alertas.append("conta extra com poder de root")
    if a.get("permit_root_login")=="yes":
        pontos-=20; alertas.append("SSH aceita root direto")
    if a.get("password_authentication")=="yes":
        pontos-=10; alertas.append("SSH aceita senha")
    if a.get("sudoers_modo") not in (None,"440","400"):
        pontos-=15; alertas.append("/etc/sudoers com permissao errada")
    if a.get("etc_gravavel_todos",0)>0:
        pontos-=15; alertas.append("arquivos em /etc gravaveis por todos")
    return max(0,pontos),alertas
def relatorio(auditoria):
    pontos,alertas=avaliar(auditoria)
    nivel="FORTE" if pontos>=90 else "MEDIO" if pontos>=60 else "FRACO"
    return pontos,nivel,alertas
def teste():
    limpo=dict(shadow_modo="640",uid_zero=["root"],permit_root_login="no",
               password_authentication="no",sudoers_modo="440",etc_gravavel_todos=0)
    checks=[('limpo 100 FORTE',relatorio(limpo)[:2]==(100,"FORTE")),
            ('alerta gera recomendacao',len(relatorio({**limpo,"shadow_modo":"666"})[2])>0)]
    for n,ok in checks: print(('ok - ' if ok else 'FALHOU - ')+n)
    print(f"OK - {sum(o for _,o in checks)}/{len(checks)} verificacoes aprovadas")
    return 0 if all(o for _,o in checks) else 1
if __name__=='__main__':
    if '--teste' in sys.argv: sys.exit(teste())
    print("Rode a auditoria em contribuicao-linux para o placar do seu sistema.")
