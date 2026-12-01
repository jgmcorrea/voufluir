import sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
pdfmetrics.registerFont(TTFont('DV','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'))
registerFontFamily('DV', normal='DV', bold='DVB', italic='DV', boldItalic='DVB')
VERDE=colors.HexColor('#2c5016'); LAR=colors.HexColor('#e8661f'); CINZA=colors.HexColor('#5a6452')
st=lambda n,**k: ParagraphStyle(n, fontName=k.pop('f','DV'), fontSize=k.pop('s',10), leading=k.pop('l',13.6), **k)
P=st('p',alignment=TA_JUSTIFY,spaceAfter=2); B=st('b',leftIndent=12,bulletIndent=2,spaceAfter=1.5,bulletFontName='DV')
H1=st('h1',f='DVB',s=18,l=22,textColor=VERDE); SUB=st('sub',s=10,textColor=CINZA)
H2=st('h2',f='DVB',s=11.5,l=15,textColor=LAR,spaceBefore=9,spaceAfter=3); H3=st('h3',f='DVB',s=10,l=13.5,textColor=VERDE,spaceBefore=5,spaceAfter=2)
def bl(t,ch='•'): return Paragraph(t,B,bulletText=ch)
E=[]
cab=Table([[Image('/home/claude/voufluir/flowcamp/arte.jpg', width=22*mm, height=27.5*mm), [Paragraph('Recado importante — Flow Camp', H1), Spacer(1,3), Paragraph('Mensagem enviada aos pais na semana do evento · 4 a 6 de dezembro de 2026', SUB)]]], colWidths=[26*mm,None])
cab.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),0)])); E+=[cab,Spacer(1,6),Paragraph('Olá, família! Seguem informações essenciais:',P)]
E+=[Paragraph('Local',H2), Paragraph('<b>Igreja Movimento Vou Fluir</b> — Rua Buenos Aires, 321 – Ponta Aguda',P)]
E+=[Paragraph('Check-in',H2), Paragraph('<b>Dia 04/12</b>, das <b>13h até 14h</b>. Durante o check-in:',P),
    bl('Recolheremos os medicamentos identificados com nome e instruções'),
    bl('Receberemos a autorização impressa e assinada pelos pais/responsáveis (teremos cópias no local para assinatura)'),
    bl('Os pais conhecerão o local onde o filho dormirá e também conhecerão a equipe que cuidará deles')]
E+=[Paragraph('O que levar',H2)]+[bl(t) for t in ['Garrafinha de água','Documento','Colchão','Roupa de cama, travesseiro, coberta','Toalha de banho e de rosto','Produtos de higiene pessoal','Repelente e protetor solar','Roupa (pelo menos uma que possa molhar)','Pijama','Bíblia, caderno e caneta','Medicamentos de uso contínuo','Tênis para brincar + 1 tênis para apresentação (branco ou preto)','Chinelo','Calça preta para apresentação no culto de domingo (pode ser jeans; meninas, de preferência, devem evitar calça legging)','Camiseta preta ou branca dos teens (Seguidor de Jesus) para apresentação no culto de domingo. Haverá camiseta para adquirir no dia do check-in, ou é possível pedir emprestado com quem já tem. Se precisar de auxílio para isso, nos comunique.']]
E+=[Spacer(1,3),Paragraph('<b>Celular:</b> de preferência, deixar em casa. Caso levem, será recolhido pela liderança e devolvido no término do evento.',P)]
E+=[Paragraph('Equipe e cuidado com os adolescentes',H2)]+[bl(t) for t in ['A equipe da JOCUM de Campo Grande estará dormindo com os participantes todos os dias. Todos os obreiros são experientes, responsáveis e treinados para os retiros Flow Camp.','Obreiros homens ficarão com os meninos.','Obreiras mulheres ficarão com as meninas.','A missionária Deni é parte da equipe e participará ativamente desde o café da manhã até a hora de dormir, organizando e cuidando de todos os participantes.','Os pastores Allan e Ana estarão presentes na maioria das programações.','A liderança Isadora, João, Thaís e Felipe estará presente em todas as programações.','Alguns obreiros do Vou Fluir estarão trabalhando na cozinha e em atividades de apoio.']]
E+=[Paragraph('Converse com seu filho sobre',H2)]+[bl(t,'✔') for t in ['Ser participativo','Evitar “panelinhas” – todos juntos!','Respeitar a equipe','Banhos rápidos e respeito aos horários','Caso você não queira que seu filho consuma algum item do cardápio (como refrigerante e doces), converse com ele, pois esses itens serão oferecidos a todos']]
card=[Paragraph('Cardápio completo',H2),
 Paragraph('Dia 04/12 (sexta-feira)',H3), bl('Jantar (19h30): hambúrguer'), bl('Lanche antes de dormir: bolachas + chá'),
 Paragraph('Dia 05/12 (sábado)',H3), bl('Café da manhã: pão, queijo, presunto, margarina, doce de leite, bolo seco ou nega maluca, fruta, iogurte, sucrilhos, café, leite e Nescau'), bl('Almoço: churrasco'), bl('Café da tarde: bolos e salgados'), bl('Jantar: cachorro-quente'), bl('Lanche antes de dormir: bolachas + chá'),
 Paragraph('Dia 06/12 (domingo)',H3), bl('Café da manhã: pão, queijo, presunto, margarina, doce de leite, bolo seco ou nega maluca, fruta, iogurte, sucrilhos, café, leite e Nescau'), bl('Almoço: macarronada'), bl('Café da tarde: bolos e salgados'),
 Spacer(1,3), Paragraph('<b>Bebidas:</b> sucos, água com e sem gás, refrigerante.',P)]
E.append(KeepTogether(card))
E+=[Paragraph('Segurança e fotos',H2), bl('Para a segurança de todos, os portões da igreja permanecerão sempre trancados.'), bl('Fotos serão enviadas esporadicamente no grupo. Evitaremos filmagens para garantir conforto e espontaneidade.')]
E+=[Paragraph('Encerramento',H2), Paragraph('<b>Dia 06/12, às 19h30</b>, no culto Fluir da Família. Teremos uma apresentação especial! Convide a família e os amigos para estarem nesse dia.',P)]
def rodape(c,d):
    c.saveState(); c.setFont('DV',7.5); c.setFillColor(CINZA); c.drawString(18*mm,8*mm,'Flow Camp 2026 · Movimento Vou Fluir'); c.drawRightString(A4[0]-18*mm,8*mm,f'Página {d.page}'); c.restoreState()
SimpleDocTemplate(sys.argv[1], pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=13*mm, bottomMargin=14*mm, title='Recado importante - Flow Camp 2026', author='Movimento Vou Fluir').build(E,onFirstPage=rodape,onLaterPages=rodape)
