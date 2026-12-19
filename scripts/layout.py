from source import ROOT
from html import escape

CSS="""
*{box-sizing:border-box}body{margin:auto;max-width:980px;padding:4vw;background:#f4f6f2;color:#132f37;font:17px/1.55 system-ui,sans-serif}
nav,footer{display:flex;justify-content:space-between;gap:14px;flex-wrap:wrap;border-top:2px solid;padding:16px 0;font:600 14px monospace}
a{color:#006958}h1{font-size:clamp(34px,6vw,65px);letter-spacing:-.05em;line-height:1.04;margin:38px 0 24px}
h2{font-size:26px;line-height:1.15;letter-spacing:-.025em}p{max-width:72ch}
header{padding-bottom:20px}header p{font-size:21px}
section{padding:clamp(14px,3vw,34px);background:white;margin-bottom:20px;border-radius:16px;break-inside:avoid}
section>:first-child{margin-top:0}strong{color:#087262}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
td,th{padding:12px 5px;text-align:left;border-bottom:1px solid #dfe7e5;vertical-align:top}
th{font-size:14px;color:#49616a}svg{width:100%;height:auto}button{font:inherit;background:white;border:1px solid #bdcdca;padding:6px 12px;border-radius:22px;cursor:pointer;margin:3px}
button[aria-pressed=true]{background:#132f37;color:white}
aside{background:#123842;color:white;border-radius:15px;padding:24px;margin:18px 0;font-size:19px}
code{overflow-wrap:anywhere}small{color:#476069}
@media(max-width:600px){table{font-size:13px}td,th{padding:8px 2px}table.stack tr{display:block;margin-bottom:16px}table.stack td{display:block}table.stack th{display:none}table.stack td:first-child{font-weight:bold}}
@media print{button{display:none}circle{visibility:visible!important}body{padding:0;font-size:12px}h1{font-size:32px}}
"""
def page(name,title,content):
    link='harness' if name=='report' else 'report'
    label='Как устроен проект' if link=='harness' else 'К исследованию'
    nav=f'<nav>PALMER / 0{1 if name=="report" else 2} <a href="{link}.html">{label} →</a></nav>'
    doc=f"""<!doctype html><html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title><style>{CSS}</style></head>
<body>{nav}<main><header><h1>{title}</h1></header>{content}</main>
<footer>PALMER PENGUINS · 2026 <a href="../README.md">README ↗</a></footer></body></html>"""
    folder=ROOT/'reports'
    folder.mkdir(exist_ok=True)
    (folder/(name+'.html')).write_text(doc,newline=chr(10),encoding='utf8')
