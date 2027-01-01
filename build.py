"""Build just the project cards in README.md using Python 3.9+."""
import json
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parent
START, END = '<!-- projects:start -->', '<!-- projects:end -->'


def card(project, single):
    title = escape(project['title'])
    url = project['url']
    if urlsplit(url).scheme != 'https' or not urlsplit(url).netloc:
        raise ValueError('Use a full HTTPS project URL')
    width = '100%' if single else '50%'
    span = ' colspan="2"' if single else ''
    parts = [f'<td width="{width}"{span} valign="top">',
             f'<h3><a href="{escape(url)}">{title}</a></h3>']
    image = project.get('image')
    if image:
        path = (ROOT / image).resolve()
        path.relative_to((ROOT / 'assets').resolve())
        if path.is_file():
            src = quote(path.relative_to(ROOT).as_posix())
            alt = escape(project.get('alt') or project['title'] + ' screenshot')
            parts.append(f'<p><img src="{src}" width="100%" alt="{alt}"></p>')
        else:
            print('Image omitted until available:', image)
    parts.append('<p>' + escape(project['description']) + '</p>')
    tags = ' '.join(f'<code>{escape(tool)}</code>' for tool in project['tools'])
    parts.extend([f'<p>{tags}</p>', '</td>'])
    return '\n'.join(parts)


def grid(projects):
    rows = []
    for i in range(0, len(projects), 2):
        pair = projects[i:i+2]
        cells = [card(p, len(pair) == 1) for p in pair]
        rows.append('\n'.join(['<tr>', *cells, '</tr>']))
    return '\n'.join(['<table>', *rows, '</table>']) if rows else ''


def build():
    target = ROOT / 'README.md'
    original = target.read_text(encoding='utf-8')
    if original.count(START) != 1 or original.count(END) != 1 or original.index(START) > original.index(END):
        raise ValueError('Check the project markers in README.md')
    files = sorted((ROOT / 'projects').glob('*.json'))
    if not files:
        raise ValueError('No project files found. README unchanged.')
    projects = [json.loads(f.read_text(encoding='utf-8-sig')) for f in files]
    updated = original.split(START)[0] + START + '\n\n' + grid(projects) + '\n\n' + END + original.split(END)[1]
    if original != updated:
        target.write_text(updated, encoding='utf-8')
    print('Project cards:', len(projects))


if __name__ == '__main__':
    build()
