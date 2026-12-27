#!/bin/bash
# Construit la version GitHub Pages du site à partir de /home/claude/site/index.html
set -e
SRC=/home/claude/site/index.html; DST=${DST:-/home/claude/macrofacile}
python3 - "$SRC" "$DST/index.html" <<'PY'
import sys
src=open(sys.argv[1],encoding='utf8').read()
src=src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
head=('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
      '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
      '<meta name="description" content="L’économie expliquée simplement : PIB, inflation, monnaie, banques, salaires… Séries courtes, quiz et lexique gratuits.">\n'
      '<link rel="canonical" href="https://macrofacile.fr/">\n'
      '<meta name="google-site-verification" content="znZ2GsI6DpuCy7bgrgvhDMdlPqVB4ZQ-3X3z7O7dbHM">\n'
      '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Macro facile !","url":"https://macrofacile.fr/","description":"L’économie expliquée simplement, avec des séries, des quiz et un lexique gratuits.","inLanguage":"fr"}</script>\n'
      '<meta property="og:title" content="Macro facile ! Apprendre l’économie, facilement">\n'
      '<meta property="og:description" content="Séries, quiz et lexique gratuits pour comprendre l’économie simplement.">\n'
      '<meta property="og:type" content="website">\n'
      '<meta property="og:url" content="https://macrofacile.fr/">\n'
      '<meta property="og:image" content="https://macrofacile.fr/og-image.png">\n'
      '<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
      '<meta name="twitter:card" content="summary_large_image">\n'
      '<link rel="icon" href="/favicon.ico" sizes="any">\n'
      '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">\n'
      '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
      '<meta name="theme-color" content="#121212">\n')
i=src.index('</style>')+len('</style>')
links='<style>.seo-links a{color:inherit}</style><nav class="seo-links" style="margin-top:14px;font-size:13px;line-height:1.9">Les séries : <a href="/pib/">Le PIB</a> · <a href="/demande/">La demande</a> · <a href="/monnaie/">La monnaie</a> · <a href="/croissance/">La croissance</a> · <a href="/banques/">Les banques</a> · <a href="/salaires/">Les salaires</a> · <a href="/inflation/">L’inflation</a> · <a href="/pays-riches/">Les pays riches</a> · <a href="/progres-technique/">Le progrès technique</a> · <a href="/ia-emploi/">L’IA et l’emploi</a> · <a href="/marches-financiers/">Les marchés financiers</a> · <a href="/depenser-epargner/">Dépenser ou épargner</a> · <a href="/lexique/">Lexique</a></nav>'
src=src.replace('</footer>',links+'</footer>',1)
out=head+src[:i]+'\n</head>\n<body>\n'+src[i:]+'\n</body>\n</html>\n'
open(sys.argv[2],'w',encoding='utf8').write(out)
PY
echo "macrofacile.fr" > "$DST/CNAME"
touch "$DST/.nojekyll"
printf '# Macro facile !\n\nQuiz, lexique et séries pour comprendre l’économie simplement.\n\nSite : https://macrofacile.fr · Instagram : [@macrofacile](https://www.instagram.com/macrofacile/)\n' > "$DST/README.md"

# pages pour Google
(cd /home/claude/promo && node seo-dump.js "$DST/index.html") && python3 /home/claude/build-seo.py "$DST"
