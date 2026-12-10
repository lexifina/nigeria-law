"""Appends the Constitution (Fifth Alteration) (No. 37) Act, 2023 to constitution/ (append-only: one new commit).

    python -X utf8 append.py --repo DIR [--src DIR] [--dry-run]
    python -X utf8 append.py --repo DIR [--src DIR] --sixth-alteration-note

The second form records the Constitution of the Federal Republic of Nigeria, 1999 (Sixth Alteration) Act, 2026
(state police), signed by the President on 8 December 2026, in constitution/notes.json and one line of
constitution/README.md, and commits that (Kind: documentation). No official text of the Act as assented is
published online yet, so the constitution's own files are not changed; the note cites the State House statement
(STATE_HOUSE, checked for the sentences quoted in the note) and says what the Act changes per that statement.

The Act substitutes a new section 291 (one retirement age, seventy, and one pension rule for every judicial
officer of a superior court of record). Its commencement bracket is blank; the President assented on 8 June 2023,
the day it took effect. The script:

1. downloads (or reads from --src) the Policy and Legal Advocacy Centre's scan of the certified true copy, with the
   Clerk's certificates and the President's assent, and checks its sha256 below. The PDF has no text layer: the
   wording below was transcribed from it page by page;
2. writes the Act as enacted to constitution/alterations/fifth-alteration-no-37-2023/ (front matter, sections 1-3),
   in the layout of the other Fifth Alteration Acts there;
3. applies section 2 of the Act to constitution/section-291.md (the whole section is replaced; the heading is kept);
4. writes constitution/README.md and makes one commit dated noon Africa/Lagos on 2023-06-08, committer Lexifina,
   with In-force, Source and Kind trailers.

Run it on a clean checkout of main; it refuses if section-291.md already reads "superior courts of record".
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

PAGE = ('https://placng.org/i/documents/constitution-of-the-federal-republic-of-nigeria-1999-fifth-alteration-'
        'no-37-act-2023/')
PDF = ('https://placng.org/i/wp-content/uploads/2023/06/Constitution-of-the-Federal-Republic-of-Nigeria-1999-'
       'Fifth-Alteration-No.-37-Act-2023-.pdf')
SHA = 'dc1d9ef508ba4d464c73f53ca0587937a9f3e4806f57830cb4976e66dc01529d'
TITLE = 'Constitution of the Federal Republic of Nigeria, 1999 (Fifth Alteration) (No. 37) Act, 2023'
DIR = 'constitution/alterations/fifth-alteration-no-37-2023'

S291 = """# 291. Tenure of office and pension right of Judicial Officers
(1) A judicial officer appointed to any of the superior courts of record specified in section 6 (5) of this \
Constitution may retire when he attains the age of sixty-five years and he shall cease to hold office when he \
attains the age of seventy years.
(2) Any person who has held office as a judicial officer of a superior court of record —
(a) for a period of not less than ten years shall, if he retires at or after the age of sixty-five years, be \
entitled to pension for life at a rate equivalent to his last annual salary and all allowances in addition to any \
other retirement benefit to which he may be entitled;
(b) for a period of less than ten years shall, if he retires at or after the age of sixty-five years, be entitled \
for pension for life at a rate as in paragraph (a) of this subsection pro-rata the number of years he served as a \
judicial officer in relation to the period of ten years, and all allowances in addition to other retirement \
benefits to which he may be entitled under his terms and conditions of service; and
(c) in any other case, shall be entitled to such pension and other retirement benefits as may be regulated by an \
Act of the National Assembly.
(3) All pensions, allowances and other retirement benefits to which a judicial officer may be entitled, shall be a \
charge upon the Consolidated Revenue Fund of the Federation and shall be paid directly by the National Judicial \
Council.
(4) Subject to the provisions of this section of the Constitution, the provisions of any other law that provides \
for pensions, gratuities and other retirement benefits for persons in the Public Service of the Federation or of a \
State shall apply.
"""

ACT = {
    'title.md': f"""# {TITLE}

Explanatory memorandum: This Act alters the Constitution of the Federal Republic of Nigeria, 1999 to ensure \
uniformity in the retirement age and pension rights of judicial officers of superior courts of record.

An Act to alter the Constitution of the Federal Republic of Nigeria, 1999 to ensure uniformity in the retirement \
age and pension rights of judicial officers of superior courts of record; and for related matters.

[ ] Commencement

ENACTED by the National Assembly of the Federal Republic of Nigeria —

Passed by the Senate: 2nd May, 2023. Passed by the House of Representatives: 8th January, 2023 (as printed in the \
Schedule). Certified by Sani Magaji Tambawal, Clerk to the National Assembly, June 2023. I ASSENT: Bola \
Ahmed Tinubu, President of the Federal Republic of Nigeria, 08 June, 2023.
""",
    'section-001.md': """# 1. Alteration of the Constitution
The Constitution of the Federal Republic of Nigeria, 1999 (in this Act referred to as "the Principal Act") is \
altered as set out in this Act.
""",
    'section-002.md': '# 2. Substitution for section 291\nSubstitute for section 291 of the Principal Act, a new '
                      'section "291" —\n"' + S291.split('\n', 1)[1].replace('(1) ', '291. (1) ', 1).rstrip('\n')
                      + '"\n',
    'section-003.md': f"""# 3. Citation
This Act may be cited as the Constitution of the Federal Republic of Nigeria (Fifth Alteration) (No. 37) Act, 2023.
""",
}

README = f"""# Constitution of the Federal Republic of Nigeria, 1999

One file per section (`section-291.md` is section 291), the preamble and the seven Schedules. The Alteration Acts
of 2023 are kept as enacted under `alterations/`.

| Change | In force | Source |
| --- | --- | --- |
| {TITLE}: new section 291 (applied to `section-291.md`) | 2023-06-08 (assent) | <{PDF}> |

Source: Policy and Legal Advocacy Centre, scan of the certified true copy with the President's assent
(<{PAGE}>), sha256 `{SHA}`; no text layer, transcribed page by page. Retrieved 2026-12-10; recreated by
`tools/constitution/append.py`.

Not applied here: the sixteen Fifth Alteration Acts of March 2023 under `alterations/` are held as enacted only.
"""

MSG = f"""{TITLE}: new section 291, in force 2023-06-08

Section 291 is replaced: every judicial officer of a superior court of record may retire at sixty-five and leaves
office at seventy (before, judges of courts other than the Supreme Court and Court of Appeal left at sixty-five),
with one pension rule (ten years' service) charged on the Consolidated Revenue Fund and paid by the National
Judicial Council. The Act as enacted is added under {DIR}/.

Kind: constitution
In-force: 2023-06-08
In-force-basis: the President's assent, 08 June 2023 (the commencement bracket is blank)
Text-source: scanned certified true copy (6 pages, no text layer), transcribed page by page
Source: {PDF}
Source-page: {PAGE}
"""


def git(repo, *a, env=None):
    return subprocess.run(['git', '-C', str(repo), *a], check=True, capture_output=True, text=True,
                          env=env).stdout.strip()


STATE_HOUSE = 'https://statehouse.gov.ng/president-tinubu-signs-into-law-the-state-police-bill/'
SIXTH_CHECK = ['With the stroke of this pen, I sign into law the Constitution of the Federal Republic of Nigeria, '
               '1999 (Sixth Alteration) Bill, 2026',
               'moves policing from the exclusive legislative list to the concurrent legislative list',
               'December 8, 2026']
SIXTH_NOTES = {'status': [], 'notes': [{
    'provision': 'Sections 214-216; Second Schedule (Exclusive and Concurrent Legislative Lists)',
    'note': ('Constitution of the Federal Republic of Nigeria, 1999 (Sixth Alteration) Act, 2026 (state police): '
             'signed into law by the President on 8 December 2026; per the State House statement it moves policing '
             'from the Exclusive Legislative List to the Concurrent Legislative List and provides for the '
             'establishment of State police. In force on assent unless the Act provides otherwise (its commencement '
             'clause not yet seen). The Act as assented is not published online by an official source yet, so its '
             'text is not applied to the files in this folder, which show the Constitution before this Act.'),
    'date': '2026-12-08',
    'source': STATE_HOUSE}]}
SIXTH_README = ('Not yet applied: the Constitution (Sixth Alteration) Act, 2026 (state police), assented 2026-12-08 '
                '(<' + STATE_HOUSE + '>); no official text of the Act is online yet. See [notes.json](notes.json).')


def sixth_alteration_note(a):
    import html as _html
    import re as _re
    p = a.src / 'statehouse-sixth-alteration.html'
    if not p.exists():
        req = urllib.request.Request(STATE_HOUSE, headers={'User-Agent': 'Mozilla/5.0'})
        p.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    page = _re.sub(r'<[^>]+>', ' ', p.read_bytes().decode('utf-8', 'replace'))
    page = _re.sub(r'\s+', ' ', _html.unescape(page)).replace('\u2019', "'")
    for s in SIXTH_CHECK:
        if s not in page:
            sys.exit('statement does not contain: ' + s)
    notes = a.repo / 'constitution' / 'notes.json'
    notes.write_bytes((json.dumps(SIXTH_NOTES, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
    readme = a.repo / 'constitution' / 'README.md'
    text = readme.read_bytes().decode('utf-8').replace('\r\n', '\n')
    if SIXTH_README not in text:
        readme.write_bytes((text.rstrip('\n') + '\n\n' + SIXTH_README + '\n').encode('utf-8'))
    if a.dry_run:
        return
    git(a.repo, 'add', '--sparse', 'constitution/notes.json', 'constitution/README.md', 'tools/constitution/append.py')
    head = int(git(a.repo, 'log', '-1', '--format=%ct'))
    now = '@%d +0000' % max(int(datetime.now(timezone.utc).timestamp()), head + 1)
    env = dict(os.environ, GIT_AUTHOR_NAME='Lexifina', GIT_AUTHOR_EMAIL='nigeria-law@lexifina.com',
               GIT_AUTHOR_DATE=now, GIT_COMMITTER_DATE=now)
    msg = ('constitution/notes.json: Constitution (Sixth Alteration) Act, 2026 (state police), assented 2026-12-08, '
           'text not yet applied\n\n'
           'The President signed the Constitution of the Federal Republic of Nigeria, 1999 (Sixth Alteration) Act,\n'
           '2026 on 8 December 2026 (State House statement). It moves policing from the Exclusive to the Concurrent\n'
           'Legislative List and provides for State police. No official text of the Act as assented is online yet,\n'
           'so the sections and Schedules are unchanged; the gap is recorded in constitution/notes.json.\n\n'
           'In-force: 2026-12-08\nIn-force-basis: presidential assent, 8 December 2026 (commencement clause not seen)\n'
           'Source: ' + STATE_HOUSE + '\nKind: documentation\n')
    git(a.repo, '-c', 'user.name=Lexifina', '-c', 'user.email=nigeria-law@lexifina.com', 'commit', '-q', '-m', msg,
        env=env)
    print(git(a.repo, 'rev-parse', 'HEAD'))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', type=Path, default=Path('src'))
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--sixth-alteration-note', action='store_true')
    a = ap.parse_args()
    a.src.mkdir(parents=True, exist_ok=True)
    if a.sixth_alteration_note:
        return sixth_alteration_note(a)
    p = a.src / 'no37.pdf'
    if not p.exists():
        req = urllib.request.Request(PDF, headers={'User-Agent': 'Mozilla/5.0'})
        p.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    got = hashlib.sha256(p.read_bytes()).hexdigest()
    if got != SHA:
        sys.exit(f'sha256 {got} != {SHA}')
    s291 = a.repo / 'constitution' / 'section-291.md'
    if 'superior courts of record' in s291.read_text(encoding='utf-8'):
        sys.exit('section-291.md already holds the No. 37 text')
    files = {f'{DIR}/{k}': v for k, v in ACT.items()}
    files['constitution/section-291.md'] = S291
    files['constitution/README.md'] = README
    if a.dry_run:
        for k, v in files.items():
            print(f'== {k}\n{v}')
        return
    for k, v in files.items():
        (a.repo / k).parent.mkdir(parents=True, exist_ok=True)
        (a.repo / k).write_bytes(v.encode('utf-8'))
    git(a.repo, 'add', *files, 'tools/constitution/append.py')
    env = dict(os.environ, GIT_AUTHOR_NAME=TITLE, GIT_AUTHOR_EMAIL='plac-18845@placng.org.invalid',
               GIT_AUTHOR_DATE='2023-06-08T12:00:00+01:00',
               GIT_COMMITTER_DATE=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00'))
    git(a.repo, '-c', 'user.name=Lexifina', '-c', 'user.email=nigeria-law@lexifina.com', 'commit', '-q', '-m', MSG,
        env=env)
    print(git(a.repo, 'rev-parse', 'HEAD'))


if __name__ == '__main__':
    main()
