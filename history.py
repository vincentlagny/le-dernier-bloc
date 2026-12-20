"""Generate the offline version history and its translations from versions.json."""
import json
import re
from datetime import date
from html import escape
from pathlib import Path


def history():
    releases = json.loads(Path('versions.json').read_text(encoding='utf-8'))
    newest = releases[0]['version']
    previous = None
    translations = {}
    sections = []
    for i, release in enumerate(releases):
        version = release['version']
        if version is None and i == len(releases) - 1 and i:
            version = 'Premières publications'
        else:
            match = re.fullmatch(r'V([0-9]+)\.([0-9]+)([a-z]?)', version or '')
            if not match:
                raise ValueError(f'Version invalide : {version}')
            key = int(match[1]), int(match[2]), match[3]
            if previous is not None and key >= previous:
                raise ValueError('Les versions doivent être uniques et décroissantes')
            previous = key
        start = date.fromisoformat(release['date'])
        end = date.fromisoformat(release.get('until', release['date']))
        if end < start or (i and end > last_date):
            raise ValueError('Dates incohérentes dans versions.json')
        last_date = start
        label = start.strftime('%d/%m/%Y')
        if end != start:
            label += ' → ' + end.strftime('%d/%m/%Y')
        changes = release['changes']
        if not changes:
            raise ValueError(f'Aucune évolution pour {version}')
        items = []
        for row in changes:
            if len(row) != 3 or not all(isinstance(s, str) and s.strip() for s in row):
                raise ValueError(f'Trois langues requises pour {version}')
            fr, en, es = (s.strip() for s in row)
            translations[fr] = [en, es]
            items.append(f'<li>{escape(fr)}</li>')
        sections.append(f'<section><h3><span>{version}</span> <small>{label}</small></h3>'
                        f'<ul>{"".join(items)}</ul></section>')
    return newest, '\n'.join(sections), translations


def add_release():
    """Add one dated, trilingual entry. Use --milestone for the next feature release."""
    import argparse
    from datetime import datetime
    from zoneinfo import ZoneInfo
    parser = argparse.ArgumentParser(description='Ajouter une publication au journal')
    parser.add_argument('--milestone', action='store_true', help='Passer au prochain jalon')
    parser.add_argument('--change', nargs=3, action='append', required=True, metavar=('FR','EN','ES'))
    args = parser.parse_args()
    current, _, _ = history()
    major, minor, suffix = re.fullmatch(r'V([0-9]+)\.([0-9]+)([a-z]?)', current).groups()
    if args.milestone or suffix == 'z':
        new = f'V{major}.{int(minor)+1}'
    else:
        new = f'V{major}.{minor}' + (chr(ord(suffix)+1) if suffix else 'a')
    path = Path('versions.json')
    releases = json.loads(path.read_text(encoding='utf-8'))
    today = datetime.now(ZoneInfo('Europe/Paris')).date().isoformat()
    if today < releases[0]['date'] or not all(s.strip() for row in args.change for s in row):
        parser.error('Vérifier la date et les textes des trois langues')
    entry = dict(version=new, date=today, changes=args.change)
    releases.insert(0, entry)
    path.write_text(json.dumps(releases, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(new)


if __name__ == '__main__':
    add_release()
