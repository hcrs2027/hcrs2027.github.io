"""Copy the pages of the theme named in theme.json to the site root.

Usage:  python3 _scripts/apply_theme.py            (uses theme.json)
        python3 _scripts/apply_theme.py --force    (overwrite root pages that match no theme)

Each theme lives in themes/<name>/ and provides the six site pages, written with
asset paths relative to the site root. Root pages are generated: edit the theme
copy (or the theme's build script), never the root files.
"""
import hashlib, json, os, re, shutil, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
RECORD = os.path.join(ROOT, 'themes', 'applied.json')  # hashes of the pages this script last wrote
PAGES = ['index.html', 'cfp.html', 'program.html', 'keynote.html', 'papers.html', 'committee.html']


def read(path):
    with open(path, 'rb') as f:
        return f.read()


def main():
    force = '--force' in sys.argv[1:]
    with open(os.path.join(ROOT, 'theme.json')) as f:
        name = json.load(f).get('theme', '')
    themes_dir = os.path.join(ROOT, 'themes')
    available = sorted(d for d in os.listdir(themes_dir)
                       if all(os.path.isfile(os.path.join(themes_dir, d, p)) for p in PAGES))
    if not re.fullmatch(r'[a-z0-9-]+', name) or name not in available:
        sys.exit(f'theme.json: unknown theme {name!r}; available: {", ".join(available)}')

    # Refuse to overwrite a root page that was edited by hand: it matches no theme copy
    # and is not what this script wrote last time.
    sha = lambda b: hashlib.sha256(b).hexdigest()
    known = {sha(read(os.path.join(themes_dir, d, p))) for d in available for p in PAGES}
    if os.path.isfile(RECORD):
        with open(RECORD) as f:
            known |= set(json.load(f).values())
    edited = [p for p in PAGES if os.path.isfile(os.path.join(ROOT, p)) and sha(read(os.path.join(ROOT, p))) not in known]
    if edited and not force:
        sys.exit('These root pages differ from every theme and would be lost: ' + ', '.join(edited) +
                 '\nCopy the changes into themes/<name>/ first, or rerun with --force.')

    for p in PAGES:
        shutil.copyfile(os.path.join(themes_dir, name, p), os.path.join(ROOT, p))
    with open(RECORD, 'w') as f:
        json.dump({p: sha(read(os.path.join(ROOT, p))) for p in PAGES}, f, indent=2)
        f.write('\n')
    print(f'Applied theme "{name}" to {len(PAGES)} root pages.')


if __name__ == '__main__':
    main()
