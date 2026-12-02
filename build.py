# Wraps game.html (artifact fragment) into a standalone index.html for hosting anywhere.
from pathlib import Path

here = Path(__file__).parent
favicon = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0' stop-color='%23FF2F5B'/%3E"
           "%3Cstop offset='1' stop-color='%23FF8A00'/%3E%3C/linearGradient%3E%3C/defs%3E"
           "%3Crect width='64' height='64' rx='14' fill='url(%23g)'/%3E"
           "%3Ctext x='32' y='46' font-family='Arial' font-weight='900' font-size='40' fill='white' text-anchor='middle'%3Ef%3C/text%3E%3C/svg%3E")
head = (
    '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
    '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,maximum-scale=1,user-scalable=no">\n'
    '<meta name="theme-color" content="#050507">\n'
    f'<link rel="icon" href="{favicon}">\n'
    '<meta property="og:title" content="Just One More">\n'
    '<meta property="og:description" content="Like as many posts as you can before your battery dies. A game about a feed with no bottom.">\n'
    '<meta property="og:type" content="website">\n'
)
(here / 'index.html').write_text(head + (here / 'game.html').read_text(encoding='utf-8'), encoding='utf-8')
print('built index.html')
