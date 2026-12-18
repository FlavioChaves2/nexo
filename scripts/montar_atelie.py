# Recria public/atelie/index.html no modelo do professor (o mesmo de tabela-tecnico),
# mantendo a copy, os mockups e a concepção do Ateliê de Festa.
import re

SRC = r"D:\Projetos\nexo\public\tabela-tecnico\index.html"
OUT = r"D:\Projetos\nexo\public\atelie\index.html"
h = open(SRC, encoding="utf-8").read()


def rep(a, b, count=1):
    global h
    assert a in h, "não achei: " + a[:80]
    h = h.replace(a, b) if count == 0 else h.replace(a, b, count)


def sub(pat, b, flags=re.S):
    global h
    h2 = re.sub(pat, b, h, count=1, flags=flags)
    assert h2 != h, "regex sem efeito: " + pat[:80]
    h = h2


A = "/atelie/"

# ---------- HEAD ----------
rep("<title>Tabela de Preços 2027 do Técnico de Instalação</title>", "<title>Ateliê de Festa | 90 fichas visuais de ajustes em vestidos</title>")
sub(r'(<meta name="description" content=")[^"]*', r'\1Consulte 90 fichas ilustradas de prova, barra, busto e acabamento em vestidos de festa, com 4 bônus para atender, orçar e entregar.')
sub(r'(<meta property="og:title" content=")[^"]*', r'\1Ateliê de Festa: 90 fichas visuais de ajustes em vestidos')
sub(r'(<meta property="og:description" content=")[^"]*', r'\1A barra ficou torta ou o busto repuxou? Abra a ficha e confira onde marcar antes de costurar.')
rep('content="/tabela-tecnico/kit/capa-canva.jpg"', 'content="/atelie/atelie-kit.webp"')
sub(r'<link rel="preload" as="image"[^>]*>', '<link rel="preload" as="image" href="/atelie/atelie-kit.webp" fetchpriority="high">')
# pixel UTMify do técnico NÃO pode ir para esta página (Ateliê ainda sem pixel próprio)
sub(r'<!-- Pixel da UTMify desta oferta.*?pixel\.js" async defer></script>',
    '<!-- PIXEL: colocar aqui o pixel UTMify da oferta do Ateliê (window.pixelId + pixel.js) -->')
assert "6b0e1d74a26faf55bc339e32" not in h
rep("clarity('set','pagina','tabela-tecnico')", "clarity('set','pagina','atelie')")
rep("content_name:'Tabela de Precos 2027',content_category:'tabela-tecnico'", "content_name:'Atelie de Festa',content_category:'atelie'")

# ---------- HERO ----------
rep("TABELA DE PREÇOS 2027 DO TÉCNICO DE INSTALAÇÃO</h1>", "ATELIÊ DE FESTA: 90 FICHAS VISUAIS PARA AJUSTAR VESTIDOS DE FESTA</h1>")
rep("ENCONTRE O SERVIÇO, ESCOLHA A SUA FAIXA DE PREÇO E SAIBA EXATAMENTE QUANTO COBRAR, O QUE SOMAR E COMO PASSAR O ORÇAMENTO",
    "A BARRA FICOU TORTA OU O BUSTO REPUXOU? ABRA A FICHA NO CELULAR E CONFIRA ONDE MARCAR ANTES DE COSTURAR")
MOCK_RE = r'<img src="/tabela-tecnico/kit/mockup-principal-640\.webp\?v=5" srcset="[^"]*" sizes="[^"]*" alt="[^"]*" width="1090" height="940"'
sub(MOCK_RE, '<img src="/atelie/atelie-kit.webp" alt="Ateliê de Festa: 90 fichas visuais no papel e no tablet" width="1536" height="1024"')
rep("<b>+150 serviços</b> de câmeras, alarme, cerca elétrica, interfone, fibra e redes, com o preço certo para cobrar.",
    "<b>90 fichas ilustradas</b> de prova, barra, busto, cintura, alças, mangas, fechos e acabamento, com o passo a passo de cada ajuste.")
rep("<li>Preço mínimo, médio e premium de cada serviço</li><li>Tempo médio e o que está ou não incluído</li><li>Adicionais de visita, deslocamento, altura e urgência</li><li>Abre no celular e consulta na hora do orçamento</li>",
    "<li>Quatro passos ilustrados em cada ficha</li><li>Comparação do certo e do errado lado a lado</li><li>Índice clicável: vá direto à dúvida da cliente</li><li>Abre no celular ou imprime em A4 para a bancada</li>")
rep("QUERO ACESSAR A TABELA AGORA", "QUERO ACESSAR AS FICHAS AGORA")
rep('alt="Feito para técnicos de instalação"', 'alt="Feito para costureiras e ateliês"')
rep("TÉCNICOS AUTÔNOMOS E EMPRESAS DE INSTALAÇÃO DE CFTV, ALARME, CERCA ELÉTRICA, INTERFONE, FIBRA E REDES",
    "COSTUREIRAS E ATELIÊS QUE FAZEM AJUSTES EM VESTIDOS DE FESTA, FORMATURA, MADRINHA E DEBUTANTE")
rep("QUE CANSARAM DE TRABALHAR MUITO E LUCRAR POUCO EM CADA SERVIÇO", "E NÃO PODEM ERRAR A BARRA OU O BUSTO NA VÉSPERA DO EVENTO")

# ---------- CARROSSEL (10 fichas reais) ----------
car = [("novo1.webp", "Marque a barra pelo chão"), ("busto18.webp", "O busto está apertado?"), ("novo3.webp", "O forro aparece ao andar"),
       ("cintura.jpg", "Cintura de referência"), ("novo2.webp", "Ficha de ajuste"), ("busto20.webp", "Ajustes de busto"),
       ("novo4.webp", "Ficha de ajuste"), ("busto14.webp", "Ajustes de busto"), ("novo6.webp", "Ficha de ajuste"), ("busto23.webp", "Ajustes de busto")]
m = re.search(r'(<div class="[^"]*carr-track[^"]*" id="track">)(.*?)(</div></div></div></section>)', h, flags=re.S)
assert m
first = re.search(r'<div class="([^"]*)"><img', m.group(2)).group(1)
img_cls = re.search(r'<img[^>]*class="([^"]*)"', m.group(2)).group(1)
slides = "\n".join(
    f'<div class="{first}"><img loading="lazy" decoding="async" src="{A}{f}" alt="{a}" width="800" height="1131" class="{img_cls}" style="aspect-ratio:800/1131;box-shadow:0 14px 34px rgba(11,37,69,.28)"></div>'
    for f, a in car)
h = h[:m.start()] + m.group(1) + "\n" + slides + "\n" + m.group(3) + h[m.end():]
rep("Essa tabela ajuda você a encontrar o serviço, escolher a faixa certa e somar os adicionais antes de mandar o preço",
    "Veja por dentro: cada ficha mostra onde marcar, o que testar e como conferir antes de costurar")

# ---------- O QUE VOCÊ ENCONTRA ----------
rep("O que você encontra na Tabela de Preços 2027 do Técnico de Instalação", "O que você encontra no Ateliê de Festa")
rep('src="/tabela-tecnico/kit/tecnico.webp?v=5" alt="Técnico segurando a Tabela de Preços 2027" width="1000" height="1000"',
    'src="/atelie/atelie-mesa.webp" alt="Ficha de marcação da barra na bancada do ateliê" width="1536" height="1024"')
rep("Mais de 150 serviços organizados por categoria", "90 fichas organizadas em 8 cadernos")
rep("Localize o serviço que vai orçar dentro de CFTV, alarme, cerca elétrica, interfone, fibra óptica ou redes, sem precisar perguntar em grupo ou procurar preço em vários lugares.",
    "Prova e barra, ajustes de busto, cintura e quadril, alças e decotes, mangas, fechos, tecidos delicados, saia e entrega. Use o índice clicável para ir direto à dúvida da cliente.")
rep("3 faixas de preço para cada serviço", "Quatro passos ilustrados em cada ficha")
rep("Mínimo, médio e premium em cada linha, com o tempo médio de execução e a observação do que está incluído, para você escolher a faixa que combina com sua experiência e sua região.",
    "Veja a ordem das marcações e dos testes, com o material para separar antes da prova: régua, alfinetes, fita métrica, marcador e o sapato do evento.")
rep("Adicionais e pacotes prontos", "Comparação do certo e do errado")
rep("Visita técnica, km rodado, escada, telhado, urgência, noite e fim de semana, além de 18 pacotes como kit 4 câmeras, alarme completo e cerca até 30 metros.",
    "Observe lado a lado a barra desnivelada e a altura uniforme, o busto com rugas de tensão e a frente sem tensão, o forro aparente e o forro oculto.")
rep("Orçamento e reajuste sem perder cliente", "Conferência final antes de costurar")
rep("Siga a fórmula do preço final, use o modelo de orçamento rápido e veja como explicar o reajuste de 2027 para o cliente com segurança.",
    "Revise os pontos destacados no rodapé de cada ficha e a margem segura, para não cortar demais nem desmanchar a costura na véspera da festa.")

# ---------- OFERTA POR TEMPO LIMITADO ----------
rep("Tenha em um único material mais de 150 serviços de instalação com preço mínimo, médio e premium, adicionais e pacotes prontos. Pare de chutar valor, de cobrar menos que a concorrência e de esquecer de cobrar visita, deslocamento e altura.",
    "Tenha em um único material 90 fichas visuais de prova, barra, busto e acabamento em vestidos de festa. Pare de marcar a barra no olho, de abrir a costura do busto sem saber de onde vem a tensão e de refazer o ajuste na véspera do evento.")
rep("Com a tabela separada por categoria, você abre o PDF, encontra o serviço que vai executar e consulta na hora quanto cobrar, o que somar e o que deixar claro no orçamento antes de fechar com o cliente.",
    "Com as fichas separadas por caderno, você abre o PDF, toca na dúvida do índice e confere na hora onde marcar, o que testar e o que revisar antes de costurar, com a cliente ainda na prova.")

# ---------- PARA QUEM DESEJA ----------
rep("Encontrar o serviço que vai orçar e ver na hora a faixa de preço, sem precisar montar a tabela do zero.",
    "Marcar a barra de vestidos longos com o sapato do evento e deixar a altura uniforme na volta toda.")
rep("Escolher entre mínimo, médio e premium de acordo com a sua experiência, a sua região e o tipo de cliente.",
    "Entender de onde vem a tensão no busto antes de abrir a costura, sem estragar o tecido.")
rep("Somar visita, deslocamento, altura, urgência e material para não pagar para trabalhar.",
    "Registrar as alterações combinadas para a próxima prova e não esquecer nenhum detalhe.")
rep("Reajustar os preços em 2027 e passar o orçamento com segurança, sem perder o cliente.",
    "Atender, orçar e entregar o vestido com segurança, do primeiro contato à retirada.")

# ---------- TUDO O QUE VAI RECEBER ----------
sub(MOCK_RE.replace('alt="[^"]*"', 'alt="Tabela de Preços 2027"'), '<img src="/atelie/atelie-kit.webp" alt="Ateliê de Festa: 90 fichas e 4 bônus" width="1536" height="1024"')
rep("QUERO RECEBER A TABELA", "QUERO RECEBER AS FICHAS")

# ---------- 2 EM 1 (era do técnico, o Ateliê não tem) ----------
sub(r'<!-- 2 EM 1 -->.*?</section>\s*', '')

# ---------- BÔNUS ----------
rep("E não para por aí… você também recebe 4 bônus especiais", "E não para por aí… você também recebe 4 bônus para atender, orçar e entregar")

# ---------- PLANOS ----------
# qualquer mockup principal que sobrou (plano básico) vira a caixa do produto principal
while re.search(MOCK_RE, h):
    sub(MOCK_RE, '<img src="/atelie/box0.webp" alt="Ateliê de Festa: 90 fichas visuais" width="580" height="766" style="max-height:340px;width:auto;margin:0 auto"')
rep("Tabela de Preços 2027 do Técnico de Instalação</span>", "Ateliê de Festa: 90 fichas visuais</span>")
rep("Tabela de Preços 2027 do Técnico de Instalação</h4>", "Ateliê de Festa: 90 fichas visuais + 4 bônus</h4>")
rep('src="/tabela-tecnico/kit/mockup-completo-v4.webp" alt="Kit completo com 4 bônus" width="760" height="503"',
    'src="/atelie/atelie-kit.webp" alt="Kit completo com 4 bônus" width="1536" height="1024"')
sub(r'(<a href=")https://app\.zuptos\.com\.br/checkout/448aadb3dfff3ed5(" data-plan="basico")', r'\1#pricing\2')
sub(r'(<a href=")https://app\.zuptos\.com\.br/checkout/980d8c423310824e(" data-plan="completo")', r'\1#pricing\2')
rep("<p>As páginas que você viu acima são do próprio material. PDF para celular e para imprimir.</p>",
    "<p>As fichas que você viu acima são do próprio material. PDF para celular e para imprimir em A4.</p>")

# ---------- PASSO A PASSO ----------
rep('data-checks="Baixar a tabela em PDF|Consultar antes de cada orçamento|Imprimir as páginas que desejar"',
    'data-checks="Baixar as fichas em PDF|Consultar durante a prova|Imprimir só a ficha do serviço"')

# ---------- FAQ / RODAPÉ ----------
rep("SIM, QUERO A TABELA AGORA!", "SIM, QUERO AS FICHAS AGORA!")
rep("Os valores são sugestões de mão de obra e devem ser ajustados à sua região, à sua experiência e às condições de cada serviço.",
    "As fichas são material de consulta e não substituem a avaliação de cada peça e de cada tecido.")
rep("A instalação e qualquer intervenção em circuitos elétricos, em altura ou em redes devem ser realizadas por profissional capacitado, respeitando as normas de segurança aplicáveis.",
    "Teste sempre o ajuste em alinhavo antes da costura definitiva e respeite a margem disponível de cada vestido.")

# ---------- SCRIPT DE CONTEÚDO ----------
rep('var CHECKOUT = { oferta: "https://app.zuptos.com.br/checkout/059d40aec8ab45cb", basico: "https://app.zuptos.com.br/checkout/448aadb3dfff3ed5", completo: "https://app.zuptos.com.br/checkout/980d8c423310824e" };',
    '// TODO: colocar os links de checkout do Ateliê (básico e completo). Vazio = o botão leva para os planos.\nvar CHECKOUT = { oferta: "", basico: "", completo: "" };')

recebe = ["Ateliê de Festa: 90 fichas visuais de ajustes", "8 cadernos em 3 PDFs com índice clicável", "Quatro passos ilustrados em cada ficha",
          "Comparação do certo e do errado lado a lado", "Material para separar antes de cada prova", "Conferência final no rodapé de cada ficha",
          "Prova e barra: marcação, forro, fenda e acabamento", "Ajustes de busto: pences, recorte princesa, cava, bojo e corpete",
          "Cintura e quadril", "Alças e decotes", "Mangas", "Fechos e zíperes", "Tecidos delicados", "Saia e entrega do vestido",
          "Consulte no celular ou imprima em A4", "Acesso vitalício para consultar em cada prova"]
comp = ["Ateliê de Festa: 90 fichas visuais", "Bônus 1: Kit de Atendimento", "Bônus 2: Calculadora de Ajustes", "Bônus 3: 30 Mensagens para WhatsApp",
        "Bônus 4: Guia de Emergência", "Envio imediato por WhatsApp e e-mail", "Acesso vitalício ao material", "Garantia de 15 dias incondicional",
        "Clique no botão abaixo e garanta já o seu! ↴"]
bon = [("Kit de Atendimento", "PDF preenchível de quatro páginas para registrar medidas, ajustes combinados e a entrega de cada cliente.", "R$17,90"),
       ("Calculadora de Ajustes", "Calcule o preço com tempo, materiais, taxas e margem. Desconte o sinal e imprima o orçamento. Abre no navegador, mesmo sem internet.", "R$19,90"),
       ("30 Mensagens para WhatsApp", "Textos prontos para adaptar e agendar provas, enviar orçamentos, cobrar o sinal e combinar a retirada do vestido.", "R$14,90"),
       ("Guia de Emergência", "O que fazer e quando parar em 12 imprevistos, da barra solta ao zíper preso, com índice clicável.", "R$17,90")]
faq = [("Como recebo o Ateliê de Festa?", "Logo após a confirmação do pagamento, você recebe o acesso no seu WhatsApp e no seu e-mail. O material é em PDF e pode ser baixado na hora."),
       ("Preciso ter experiência com costura?", "As fichas são para quem já faz ajustes ou está começando a atender. Cada uma mostra a ordem das marcações e dos testes em quatro passos ilustrados."),
       ("Como encontro a ficha durante a prova?", "Pelo índice clicável: toque na pergunta que corresponde ao ajuste, como \"a barra ficou torta?\" ou \"o busto está apertado?\", e a ficha abre na hora."),
       ("Posso imprimir só uma ficha?", "Sim. Cada ficha cabe em uma página A4. Imprima só a do serviço e deixe na bancada."),
       ("Como uso os quatro bônus?", "O kit de atendimento e as mensagens vêm em PDF. A calculadora de ajustes é um arquivo que abre no navegador depois do download. O guia de emergência tem índice clicável."),
       ("São moldes ou aulas em vídeo?", "Não. São fichas visuais de consulta para ajustar vestidos prontos: onde marcar, o que testar e o que conferir antes de costurar."),
       ("Serve para vestido de noiva?", "As fichas tratam de vestidos de festa longos e curtos. Os mesmos princípios de barra, busto e forro ajudam em muitos modelos, mas cada peça deve ser avaliada."),
       ("Quanto tempo leva para receber o material?", "O acesso é liberado logo após a confirmação do pagamento."),
       ("O material possui garantia?", "Sim. Você tem 15 dias de garantia incondicional: se por qualquer motivo não gostar, é só pedir o reembolso e devolvemos 100% do valor.")]


def js(lst):
    return "[" + ",".join(js(x) if isinstance(x, (list, tuple)) else '"' + x.replace('\\', '\\\\').replace('"', '\\"') + '"' for x in lst) + "]"


sub(r'var recebe=\[.*?\];', lambda m: "var recebe=" + js(recebe) + ";")
sub(r'var comp=\[.*?\];', lambda m: "var comp=" + js(comp) + ";")
sub(r'var bon=\[\[.*?\]\];', lambda m: "var bon=" + js(bon) + ";")
sub(r'var faq=\[\[.*?\]\];', lambda m: "var faq=" + js(faq) + ";")
rep("/tabela-tecnico/kit/b'+(i+1)+'-capa.webp", "/atelie/box'+(i+1)+'.webp")
rep('width="760" height="504" loading="lazy" class="w-full h-full ofn"', 'width="378" height="467" loading="lazy" class="w-full h-full ofn" style="object-fit:contain"')

# ---------- POPUP de upsell (sem checkout no Ateliê) ----------
sub(r'<!-- Oferta: quem clica no básico.*?</div>\s*</div>\s*', '')
sub(r'<script>\s*\(function\(\)\{\s*if\(!CHECKOUT\.oferta\)return;.*?</script>\s*', '')

assert "Técnico" not in h and "técnico" not in h.replace("/tabela-tecnico/", ""), [x for x in re.findall(r".{40}[Tt][ée]cnico.{40}", h) if "/tabela-tecnico/" not in x]
open(OUT, "w", encoding="utf-8").write(h)
print("ok", len(h))

# ---------- OFERTA ÚNICA DE R$ 10 (decisão de 18/12: manter R$10) ----------
h = open(OUT, encoding="utf-8").read()
sub(r'<div class="[^"]*" style="background: hsl\(var\(--lp-nude\)\);.*?(?=<div class="[^"]*"><div class="[^"]*"><span class="[^"]*" style="[^"]*">⭐ Mais Vendido)', '')
rep("⭐ Mais Vendido", "⭐ Oferta única")
rep(">Plano Completo</h3>", ">Kit Completo</h3>")
rep(">R$59,90</p>", ">De R$59,90</p>")
rep(">R$27,90</span>", ">R$10,00</span>")
rep("ou 3x de R$9,96 no cartão", "pagamento único · acesso imediato")
rep("Aproveite enquanto o <br", "Aproveite enquanto o <br")
h = h.replace("Plano Completo está em", "Kit Completo está em")
h = h.replace("NO PLANO COMPLETO", "NO KIT DE R$ 10").replace("HOJE: GRÁTIS no Plano Completo", "HOJE: GRÁTIS no Kit de R$ 10")
h = h.replace("BÔNUS INCLUSO APENAS<br>NO PLANO COMPLETO", "BÔNUS INCLUSO APENAS<br>NESTA OFERTA")
h = h.replace("value:27.90", "value:10.00").replace("pl==='basico'?17.90:27.90", "10.00")
assert "R$17,90</span>" not in h and "Plano Básico" not in h
open(OUT, "w", encoding="utf-8").write(h)
print("oferta única ok")
