#!/bin/bash
# Monta haim/index.html a partir de src/
cd "$(dirname "$0")"
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Hebrew:wght@500&family=Secular+One&family=Varela+Round&display=swap" rel="stylesheet">'
{
echo '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
echo '<title>ההרפתקאות של חיים בתורה</title>'
echo '<meta name="claude:search" content="ספרייה של ספרי ילדים דיגיטליים בעברית, סדרה שבה ילד בן שמונה נכנס בכל שבוע לסיפור מפרשת השבוע. מדף של כריכות מאוירות: תיבת נח, האורחים של אברהם, וסיפורים שיגיעו בקרוב. אפשר לפתוח את הפרק החדש ולקרוא אותו עמוד אחרי עמוד, עם בחירות לאורך הדרך. Hebrew weekly Torah portion storybook series for kids.">'
echo '<meta name="theme-color" content="#1d3f8f"><link rel="manifest" href="manifest.json"><link rel="icon" href="icon-192.png"><link rel="apple-touch-icon" href="icon-512.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="חיים בתורה"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'
echo "$FONTS<style>"; cat src/book.css src/hub.css; echo '</style></head><body class="lib">'
cat <<'H'
<div id="lib"><header class="top"><div><h1>ההרפתקאות של חיים בתורה</h1><p>בכל שבוע חיים נכנס לסיפור מפרשת השבוע, פוגש את הגיבורים ועוזר להם.</p><p class="how">פרק חדש לפי הפרשה, עם בחירות ושאלות לשיחה בשולחן השבת.</p></div><div id="hero"></div></header>
<section class="shelfband"><h2>המדף של חיים</h2><div id="shelf"></div></section></div>
<section id="reader" hidden></section>
H
echo '<script>{'; cat src/art.js src/nikud.js src/reader.js src/noach.js src/vayera.js src/hub.js; echo '}</script></body></html>'
} > haim/index.html
echo "built haim/index.html"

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
