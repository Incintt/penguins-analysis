from source import ROOT
from html import escape

TEMPLATE = ROOT / '.opencode/skills/html-report/template.html'


def page(name, title, content):
    link = 'harness' if name == 'report' else 'report'
    label = 'Как устроен проект' if link == 'harness' else 'К исследованию'
    nav = f'<nav>PALMER / 0{1 if name == "report" else 2} <a href="{link}.html">{label} →</a></nav>'
    footer = f'<footer>PALMER PENGUINS · 2026 <a href="../README.md">README ↗</a></footer>'
    doc = TEMPLATE.read_text(encoding='utf-8')
    for key, value in {
        '{{title}}': escape(title),
        '{{nav}}': nav,
        '{{content}}': content,
        '{{footer}}': footer,
    }.items():
        doc = doc.replace(key, value)
    if '{{' in doc:
        raise ValueError('Незаполненный плейсхолдер в шаблоне html-report')
    folder = ROOT / 'reports'
    folder.mkdir(exist_ok=True)
    (folder / (name + '.html')).write_text(doc, newline=chr(10), encoding='utf-8')
