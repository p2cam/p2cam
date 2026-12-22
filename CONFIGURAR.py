#!/usr/bin/env python3
from pathlib import Path
from html import escape
from datetime import date
import re
root=Path(__file__).resolve().parent/'public'
email=input('E-mail real de suporte: ').strip()
if not re.fullmatch(r'[A-Za-z0-9.!#$%&\'*+/=?^_`{|}~-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',email):raise SystemExit('E-mail inválido.')
responsavel=input('Nome real ou razão social do responsável pelo REXCLOUD: ').strip()
if not responsavel or len(responsavel)>200:raise SystemExit('Informe o responsável real.')
print('Revise a política e os termos antes de publicar. Configure somente se os textos correspondem à sua operação.')
if input('Confirmar preenchimento? [s/N] ').lower().strip()!='s':raise SystemExit('Cancelado.')
for p in root.glob('*.html'):
    s=p.read_text(encoding='utf-8')
    if '@@EMAIL@@' not in s and '@@RESPONSAVEL@@' not in s:raise SystemExit('Já configurado. Use uma cópia nova do ZIP para alterar.')
    s=s.replace('@@EMAIL@@',escape(email,quote=True)).replace('@@RESPONSAVEL@@',escape(responsavel,quote=True)).replace('@@DATA@@',date.today().strftime('%d/%m/%Y'))
    s=s.replace('<meta name="robots" content="noindex">','')
    s=re.sub(r'<div class="notice" data-draft>.*?</div>\n','',s)
    p.write_text(s,encoding='utf-8')
print('Arquivos preenchidos. Publique apenas os arquivos de public/.')
