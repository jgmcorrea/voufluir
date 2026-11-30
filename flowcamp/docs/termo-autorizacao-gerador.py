import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily('DV', normal='DV', bold='DVB', italic='DV', boldItalic='DVB')
VERDE=colors.HexColor('#2c5016'); CINZA=colors.HexColor('#5a6452'); LINHA=colors.HexColor('#9aa08f')
st=lambda n,**k: ParagraphStyle(n, fontName=k.pop('f','DV'), fontSize=k.pop('s',9.6), leading=k.pop('l',13.2), **k)
P=st('p',s=9,l=12,alignment=TA_JUSTIFY,spaceAfter=3); B=st('b',f='DVB')
H1=st('h1',f='DVB',s=14,l=18,textColor=VERDE,alignment=TA_CENTER); SUB=st('sub',s=9.5,l=12.5,textColor=CINZA,alignment=TA_CENTER)
H2=st('h2',f='DVB',s=10.2,l=13,textColor=VERDE,spaceBefore=6,spaceAfter=3)
LB=st('lb',s=8.5,l=10.5,textColor=CINZA); NOTE=st('note',s=8,l=10.5,textColor=CINZA,alignment=TA_JUSTIFY)
def campos(linhas, alt=19):
    """linhas: lista de listas [(rotulo, largura_mm), ...] -> campos com linha para preencher"""
    out=[]
    for ln in linhas:
        ws=[w*mm if w else None for _,w in ln]
        t=Table([[Paragraph(r,LB) for r,_ in ln],['' for _ in ln]], colWidths=ws, rowHeights=[11,alt-11])
        t.setStyle(TableStyle([('LINEBELOW',(0,1),(-1,1),0.7,LINHA),('LEFTPADDING',(0,0),(-1,-1),2),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),0),('BOTTOMPADDING',(0,0),(-1,-1),0),('VALIGN',(0,0),(-1,-1),'BOTTOM')]))
        out+= [t, Spacer(1,5)]
    return out
def caixa(txt): return Paragraph(f'<font name="DV" size="11">☐</font>&nbsp; {txt}', P)
doc=SimpleDocTemplate(sys.argv[1], pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=12*mm, bottomMargin=12*mm,
    title='Termo de Autorização e Responsabilidade - Flow Camp 2026', author='Movimento Vou Fluir')
E=[]
cab=Table([[Image('/home/claude/voufluir/flowcamp/arte.jpg', width=20*mm, height=25*mm),
   [Paragraph('TERMO DE AUTORIZAÇÃO<br/>E RESPONSABILIDADE', H1), Spacer(1,3), Paragraph('<b>Flow Camp 2026</b> · Movimento Vou Fluir · 4 a 6 de dezembro de 2026', SUB),
    Paragraph('Acampamento para jovens de 10 a 17 anos, com pernoite na igreja', SUB)], '']], colWidths=[24*mm, None, 24*mm])
cab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0)])); E+=[cab, Spacer(1,6)]

E.append(Paragraph('1. Dados do(s) participante(s)', H2))
E+=campos([[('Nome completo',None)],[('Nome completo',None)]], alt=28)
E+=campos([[('Medicamentos de uso contínuo (de quem, nome, dose e horário) — entregar à equipe no check-in',None)]], alt=34)

E.append(Paragraph('2. Sobre o evento', H2))
E.append(Paragraph('O Flow Camp 2026 é um acampamento promovido pelo Movimento Vou Fluir, realizado nas dependências da igreja, onde os participantes irão <b>pernoitar de sexta para sábado e de sábado para domingo</b>. A programação inclui momentos de <b>ministração da Palavra, devocional, oração, dinâmicas, jogos e diversão</b>, além das refeições.', P))
E.append(Paragraph('• <b>Check-in:</b> sexta-feira, 4 de dezembro de 2026, das 13h às 14h.<br/>• <b>Encerramento:</b> domingo, 6 de dezembro de 2026, após o culto de encerramento.<br/>• <b>Acompanhamento:</b> durante todo o evento, os jovens estarão sob o cuidado de adultos da equipe do Movimento Vou Fluir e da JOCUM (Jovens Com Uma Missão), presentes em todos os momentos.<br/>• <b>Celulares:</b> serão recolhidos no check-in e devolvidos ao final do evento. Em caso de necessidade, os responsáveis poderão falar com os jovens pelos contatos da equipe.', P))

E.append(Paragraph('3. Autorização e declarações', H2))
E.append(Paragraph('Eu, responsável legal identificado(a) abaixo, <b>AUTORIZO</b> a participação do(s) jovem(ns) acima no Flow Camp 2026, incluindo o pernoite nas dependências da igreja, e <b>DECLARO</b> que:', P))
for t in ['estou ciente da programação, dos horários de check-in e de encerramento e de que o(a) jovem ficará sob os cuidados da equipe do Movimento Vou Fluir e da JOCUM durante todo o evento;',
          'as informações de saúde do(a) jovem (na inscrição e neste termo) são verdadeiras e completas, e me comprometo a avisar a equipe sobre qualquer mudança até o check-in;',
          'em caso de mal-estar, acidente ou emergência, autorizo a equipe a prestar os primeiros cuidados e, se necessário, encaminhar o(a) jovem ao atendimento médico mais próximo, sendo eu avisado(a) imediatamente;',
          'oriento o(a) jovem a respeitar a equipe, os horários, as regras de convivência e os espaços da igreja, ciente de que, em caso de comportamento que coloque em risco a si ou aos demais, serei chamado(a) para buscá-lo(a) antes do término;',
          'autorizo o uso da imagem e da voz do(a) jovem em fotos e vídeos feitos durante o evento, que poderão ser publicados nos canais do Movimento Vou Fluir (redes sociais, vídeos e telão), sem fins comerciais;',
          'objetos de valor trazidos pelo(a) jovem ficam sob a responsabilidade dele(a) e da família.']:
    E.append(Paragraph('• '+t, P))

assin=[Paragraph('4. Dados do(a) responsável e assinatura', H2)]
assin+=campos([[('Local',70),('Data',None)]], alt=26)
assin+=campos([[('Nome completo do(a) responsável',None),('Grau de parentesco',45)]], alt=28)
assin+=campos([[('Assinatura do(a) responsável',None)]], alt=32)
assin.append(Spacer(1,6)); assin.append(Paragraph('Entregue este termo assinado no check-in (sexta, 4/12, das 13h às 14h). Dúvidas: fale com a liderança do Flow Camp.', NOTE))
E.append(KeepTogether(assin))
def rodape(c,d):
    c.saveState(); c.setFont('DV',7.5); c.setFillColor(CINZA); c.drawString(18*mm,7*mm,'Flow Camp 2026 · Movimento Vou Fluir'); c.drawRightString(A4[0]-18*mm,7*mm,f'Página {d.page}'); c.restoreState()
doc.build(E,onFirstPage=rodape,onLaterPages=rodape)
