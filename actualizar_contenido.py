"""Contenido de Android/iOS y penales. No escribe sitemap.xml ni robots.txt."""
from pathlib import Path
import re
PLAY_URL='https://play.google.com/store/apps/details?id=com.falta1.app&pcampaignid=web_share'
APPLE_URL='https://apps.apple.com/us/app/nos-falta-uno/id6834519159'

def actualizar_html(source, prefix='./'):
    if '<!-- plataformas-v1 -->' in source:
        return source
    pt='lang="pt-BR"' in source
    chile='lang="es-CL"' in source
    available='Disponível para Android e iOS' if pt else 'Disponible para Android y iOS'
    download='Baixar o app' if pt else 'Descargar la app'
    lead='Baixar no' if pt else 'Descargar en'
    def stores():
        return '<div class="store-buttons">'+''.join(
            f'<a class="store-button" href="{url.replace("&","&amp;")}" aria-label="{("Baixar na" if pt and name=="App Store" else lead)} {name} ({platform})"><img src="{prefix}assets/{icon}.svg" width="26" height="30" alt="" aria-hidden="true"><span><small>{("Baixar na" if pt and name=="App Store" else lead)}</small><strong>{name}</strong></span></a>'
            for url,name,platform,icon in [(PLAY_URL,'Google Play','Android','android'),(APPLE_URL,'App Store','iOS','apple')])+'</div>'
    # La navegación lleva al bloque donde se puede elegir la tienda.
    source=re.sub(r'<a class="button dark" href="https://play.google.com/[^\"]+">[^<]+</a>(</div></nav>)',f'<a class="button dark" href="#descargar">{download}</a>\\1',source)
    source=re.sub(r'<div class="actions"><a class="button" href="https://play.google.com/[^\"]+">.*?</a>', '<div class="actions">'+stores(),source,count=1)
    source=re.sub(r'<p class="mini">[^<]+</p>', f'<p class="mini platforms-note">{available}</p>',source,count=1)
    def final(match):
        section=match.group(0).replace('class="final-cta"','class="final-cta" id="descargar"')
        return re.sub(r'<a class="button dark" href="https://play.google.com/[^\"]+">.*?</a>',stores()+f'<p class="availability">{available}</p>',section)
    source=re.sub(r'<section class="final-cta">.*?</section>',final,source)
    if pt:
        faq=f'Baixe o Falta Uno para Android no <a href="{PLAY_URL.replace("&","&amp;")}">Google Play</a> ou para iOS na <a href="{APPLE_URL}">App Store</a>. Se precisar de ajuda, escreva para suporte@falta1.net. As capturas desta página mostram a interface em espanhol; consulte os idiomas disponíveis no app.'
        eyebrow='FUTEBOL TAMBÉM NO CELULAR';title='A emoção dos pênaltis.<br>Dentro do app.'
        text='Entre uma partida e outra, continue curtindo futebol com o jogo de pênaltis do Falta Uno. Um desafio para tentar marcar do ponto de pênalti e se divertir pelo celular.'
        cta='Conheça o jogo no app';caption='Ilustração do desafio de pênaltis';alt='Ilustração de uma bola no ponto de pênalti diante do gol e do goleiro'
    else:
        faq=f'{"Descarga" if chile else "Descargá"} Falta Uno para Android desde <a href="{PLAY_URL.replace("&","&amp;")}">Google Play</a> o para iOS desde <a href="{APPLE_URL}">App Store</a>. Si necesitás ayuda, escribí a soporte@falta1.net.'
        if chile:faq=faq.replace('necesitás','necesitas').replace('escribí','escribe')
        eyebrow='EL FÚTBOL TAMBIÉN SE JUEGA EN EL CELULAR';title='La emoción de los penales.<br>Dentro de la app.'
        text='Entre partido y partido, seguí disfrutando del fútbol con el juego de penales de Falta Uno. Un desafío para intentar convertir desde el punto penal y divertirte desde el celular.'
        if chile:text=text.replace('seguí','sigue')
        cta='Conoce el juego en la app' if chile else 'Conocé el juego en la app';caption='Ilustración del desafío de penales';alt='Ilustración de una pelota en el punto penal frente al arco y al arquero'
    source=re.sub(r'(<summary>(?:¿Cómo puedo acceder a la app\?|Como posso acessar o app\?)</summary><p>).*?(</p>)',lambda m:m[1]+faq+m[2],source)
    game=f'''<!-- plataformas-v1 -->
<section class="penalties-section" id="penales"><div class="wrap section penalties-grid"><div class="penalties-copy"><div class="eyebrow">{eyebrow}</div><h2>{title}</h2><p>{text}</p><a class="button" href="#descargar">{cta}</a><p class="game-platforms">{available}</p></div><figure class="penalties-art"><img src="{prefix}assets/penales.svg" alt="{alt}" width="900" height="680" loading="lazy"><figcaption>{caption}</figcaption></figure></div></section>
'''
    return source.replace('<section class="wrap section" id="canchas">',game+'<section class="wrap section" id="canchas">',1)

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    for path in root.rglob('index.html'):
        if 'fotos' in path.parts:continue
        prefix='./' if path.parent==root else '../'
        path.write_text(actualizar_html(path.read_text(),prefix))
        print('Actualizada:',path.relative_to(root))
