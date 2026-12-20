#!/bin/bash
# Monta haim/index.html a partir de src/
cd "$(dirname "$0")"
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Hebrew:wght@500&family=Secular+One&family=Varela+Round&display=swap" rel="stylesheet">'
kid() { # $1=folder $2=hero json $3=title $4=short name $5=color
{
echo '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
echo "<title>$3</title>"
echo '<meta name="claude:search" content="ספריית ספרי ילדים דיגיטליים בעברית על ספר בראשית: בכל פרשה הגיבור נכנס לסיפור, בוחר מה לעשות בדילמות, פותר אתגר שאלות וכותב ביומן. מדף של שתים עשרה כריכות מאוירות עם כוכבים על מה שהושלם. Hebrew Torah portion storybooks for kids, interactive, with quizzes and a journal.">'
echo "<meta name=\"theme-color\" content=\"$5\"><link rel=\"manifest\" href=\"manifest.json\"><link rel=\"icon\" href=\"icon-192.png\"><link rel=\"apple-touch-icon\" href=\"icon-512.png\"><meta name=\"apple-mobile-web-app-capable\" content=\"yes\"><meta name=\"mobile-web-app-capable\" content=\"yes\"><meta name=\"apple-mobile-web-app-title\" content=\"$4\"><meta name=\"apple-mobile-web-app-status-bar-style\" content=\"black-translucent\">"
echo "$FONTS<style>"; cat src/book.css src/hub.css src/adv.css; echo '</style></head><body class="lib">'
cat <<H
<div id="lib"><header class="top"><div><h1>$3</h1><p>בכל פרשה נכנסים לסיפור, פוגשים את הגיבורים, ובוחרים מה לעשות.</p><p class="how">ספר בראשית: שתים עשרה פרשות, עם דילמות, אתגר ויומן אישי.</p></div><div id="hero"></div></header>
<section class="shelfband"><h2>ספר בראשית</h2><div class="progress"><div class="track"><div id="bar"></div></div><span id="prog"></span></div><div id="shelf"></div></section></div>
<section id="reader" hidden></section>
H
echo "<script>{const HERO=$2;"; cat src/art.js src/art-michal.js src/art-extra.js src/art-hero.js src/nikud.js src/reader2.js src/adv-common.js src/adv1.js src/adv2.js src/adv3.js src/shelf2.js; echo '}</script></body></html>'
} > $1/index.html
echo "built $1/index.html"
}
kid haim '{name:"חיים",g:0,sib:"מעיין",sg:1,key:"haim"}' 'ההרפתקאות של חיים בתורה' 'חיים בתורה' '#1d3f8f'
kid mayan '{name:"מעיין",g:1,sib:"חיים",sg:0,key:"mayan"}' 'ההרפתקאות של מעיין בתורה' 'מעיין בתורה' '#1d3f8f'

# ---- Michal ----
{
echo '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
echo "<title>מיכל בתורה</title>"
echo '<meta name="claude:search" content="ספר ילדים דיגיטלי בעברית לגיל שלוש, על בריאת העולם: יום אחרי יום, עם ציור גדול, משפט קצר שנאמר בקול, ודברים שנוגעים בהם והם קופצים ומדברים. Interactive Hebrew picture book for toddlers about the seven days of creation.">'
echo '<meta name="theme-color" content="#ff7759"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-512.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="מיכל בתורה"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
echo "$FONTS<style>"; cat src/toddler.css; echo '</style></head><body><div id="lib"><h1>הספרים של מיכל</h1><div id="shelf"></div></div><section id="reader" hidden></section>'
echo '<script>{'; cat src/art.js src/art-michal.js src/art-extra.js src/toddler.js src/michal-bria.js src/michal-bereshit.js src/michal-shelf.js
echo '}</script></body></html>'
} > michal/index.html
echo "built michal/index.html"
