#!/usr/bin/env python3
"""Builds knowledge packs: one Markdown file for each subject.

SOURCES holds a git clone of every source, at owner/name in lower case.
The guides folder next to this script holds the pages written for this
collection.
fetch_wiki.py downloads the one source that is not a git repository.
Every page keeps the name of its source, and each pack starts with the
licenses. The text is only changed to fit in one file: headings move down a
level, and pictures, page settings and comments are left out.

Usage: build_packs.py SOURCES OUTPUT [PACK...]
"""
import collections, datetime, functools, html.parser, itertools, json, pathlib, re, subprocess, sys, urllib.parse

import yaml

ROOT, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
Page = collections.namedtuple('Page', 'title text changed', defaults=[None])
OLD = 3  # Years without a change before a page is marked


def markdown(text, fallback):
    title = None
    front = re.match(r'\ufeff?---\r?\n(.*?)\r?\n---\r?\n', text, re.S)
    if front:
        found = re.search(r'^(?:title|name):\s*(.+)$', front[1], re.M)
        title = found and found[1].strip().strip('"\'')
        text = text[front.end():]
    other = re.search(r'\A\s*<!--\{\s*"Title":\s*"([^"]+)"', text) or re.search(r'\A\s*\[//\]: # \(title: (.+)\)', text)
    if other: title = title or other[1]
    text = re.sub(r'(?m)^\[//\]: # .*$|^\s*<\?code-excerpt.*\?>$', '', text)
    text = re.sub(r'<!--.*?-->', '', text.replace('\r\n', '\n'), flags=re.S)
    text = re.sub(r'!\[[^\]]*\]\([^)]*\)|<img[^>]*>|:::image.*?:::', '', text)
    text = re.sub(r'</?(?:br|div|span|p|a|center|sup|sub)\b[^>]*>', ' ', text)
    text = re.sub(r'\[([^\]]+)\]\((?!http)[^)]*\)', r'\1', text)
    lines, code = [], False
    for line in text.split('\n'):
        if line.lstrip().startswith('```'):
            code = bool(line.strip()[3:].strip('`')) or not code
        heading = None if code else re.match(r'(#{1,6})\s+(.*?)[\s#]*$', line)
        if heading:
            words = re.sub(r'\s*\{\s*[#:][^}]*\}$', '', re.sub(r'[*`]', '', heading[2]))
            if title is None or (words == title and not any(lines)):
                title = title or words
                continue
            line = '#' * min(len(heading[1]) + 1, 6) + ' ' + words
        lines.append(line.rstrip())
    return Page(title or fallback, '\n'.join(lines))


def adoc(text, fallback):
    title = None
    front = re.match(r'^(=) (.+)', text)
    if front: title = front[2].strip()
    out, code = [], False
    for line in text.split('\n'):
        if re.fullmatch(r'\s*(----+|====+|____+|\*\*\*\*+|\+\+\+\++|////+|\|===+|\.\.\.\.+)\s*', line):
            if re.match(r'\s*(----|\.\.\.\.|\+\+\+\+)', line): code = not code
            continue
        if not code:
            h = re.match(r'(={1,6}) (?=\S)', line)
            if h:
                line = '#' * len(h[1]) + ' ' + line[len(h[1]) + 1:].strip()
            elif re.match(r'^(\[.*\]|:[\w-]+!?:|ifn?def::|endif::|ifeval::|include::|//)', line.strip()):
                continue
            line = re.sub(r'<<[^,>]*,([^>]*)>>', r'\1', line)
            line = re.sub(r'<<([^>]*)>>', r'\1', line)
            line = re.sub(r'(?:xref|link|https?):[^\[]*\[([^\]]*)\]', r'\1', line)
            line = re.sub(r'(?:kbd|btn|menu):\[([^\]]*)\]', r'\1', line)
            line = re.sub(r'`\+([^`]*)\+`', r'`\1`', line)
        out.append(line)
    return markdown('\n'.join(out), title or fallback)


def rst(text, fallback):
    lines, out, levels, i = text.split('\n'), [], [], 0
    mark = lambda s: bool(re.fullmatch(r'([=\-~^"\'#*+`.:_])\1{2,}', s.rstrip()))
    while i < len(lines):
        line = lines[i]
        over = mark(line) and i + 2 < len(lines) and mark(lines[i + 2]) and lines[i + 1].strip()
        under = (not over and re.search(r'\w', line) and not line.startswith((' ', '.. '))
                 and not mark(line) and i + 1 < len(lines) and mark(lines[i + 1])
                 and len(lines[i + 1].rstrip()) >= len(line.rstrip()) - 1)
        if over or under:
            key = (lines[i][0], True) if over else (lines[i + 1][0], False)
            words = (lines[i + 1] if over else line).strip()
            if key not in levels:
                levels.append(key)
            out.append('#' * min(levels.index(key) + 1, 6) + ' ' + words)
            i += 3 if over else 2
            continue
        if not re.match(r'\.\. (SPDX|_|toctree|include|kernel-doc|image|figure|contents|meta)|\s+:(maxdepth|caption|numbered|glob|hidden):', line):
            out.append(re.sub(r':(?:c:)?\w+:`[~!]?([^`<]+?)(?:\s*<[^>]*>)?`', r'\1', line))
        i += 1
    return markdown('\n'.join(out), fallback)


class _Html(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip, self.pre = [], 0, False

    def handle_starttag(self, tag, attrs):
        if tag in ('style', 'script', 'head'): self.skip += 1
        elif re.fullmatch('h[1-6]', tag): self.out.append('\n\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'li': self.out.append('\n- ')
        elif tag == 'pre': self.pre = True; self.out.append('\n```\n')
        elif tag in ('p', 'div', 'tr', 'ul', 'ol', 'br', 'table'): self.out.append('\n')
        elif tag in ('td', 'th'): self.out.append(' | ')

    def handle_endtag(self, tag):
        if tag in ('style', 'script', 'head'): self.skip -= 1
        elif tag == 'pre': self.pre = False; self.out.append('\n```\n')
        elif re.fullmatch('h[1-6]|p', tag): self.out.append('\n')

    def handle_data(self, data):
        if self.skip <= 0:
            self.out.append(data if self.pre else re.sub(r'\s+', ' ', data))


class _Wiki(_Html):
    VOID = set('br img hr input meta link wbr source area col'.split())
    SKIP = set('navbox reference references reflist mw-references-wrap linenos noprint mw-editsection toc ambox catlinks mw-empty-elt mw-cite-backlink magnify'.split())
    hide = 0

    def handle_starttag(self, tag, attrs):
        if self.hide:
            self.hide += tag not in self.VOID
        elif tag not in self.VOID and (self.SKIP & set((dict(attrs).get('class') or '').split()) or tag == 'div' and re.search(r'float:\s*right', dict(attrs).get('style') or '')):
            self.hide = 1
        elif re.fullmatch('h[2-6]', tag): self.out.append('\n\n' + '#' * (int(tag[1]) - 1) + ' ')
        elif tag == 'dt': self.out.append('\n')
        elif tag == 'dd': self.out.append('\n  ')
        else: super().handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if self.hide: self.hide -= tag not in self.VOID
        else: super().handle_endtag(tag)

    def handle_data(self, data):
        if not self.hide: super().handle_data(data)


def wiki():
    base = ROOT / 'warcraft.wiki.gg'
    for title, page in sorted(json.loads((base / 'pages.json').read_text())['pages'].items()):
        parser = _Wiki(); parser.feed((base / 'pages' / page['file']).read_text())
        text = re.sub(r'\n[ \t]*\n\s*\n', '\n\n', ''.join(parser.out))
        address = 'https://warcraft.wiki.gg/wiki/' + urllib.parse.quote(title.replace(' ', '_'))
        yield markdown(f'# {title}\n\nSource: {address}\n\n{text}', title)._replace(changed=page.get('changed', ''))


def web(text, fallback):
    parser = _Html(); parser.feed(text)
    return markdown(re.sub(r'\n{3,}', '\n\n', ''.join(parser.out)), fallback)


class _DocBook(html.parser.HTMLParser):
    BLOCKS = 'para simpara listitem row varlistentry refnamediv term screen programlisting synopsis'.split()

    def __init__(self):
        super().__init__()
        self.out, self.depth, self.skip, self.pre = [], 0, 0, 0

    def handle_starttag(self, tag, attrs):
        if tag in ('indexterm', 'refmeta'): self.skip += 1
        elif self.skip: return
        elif re.fullmatch(r'sect\d|refsect\d|chapter|refentry', tag): self.depth += 1
        elif tag in ('heading', 'refentrytitle'): self.out.append('\n\n' + '#' * min(self.depth or 1, 6) + ' ')
        elif tag in ('screen', 'programlisting', 'synopsis'): self.pre += 1; self.out.append('\n```\n')
        elif tag == 'refname': self.out.append('\n\n# ' if not any('# ' in o for o in self.out) else '\n')
        elif tag == 'refpurpose': self.out.append('\n\n')
        elif tag == 'entry': self.out.append(' | ')
        elif tag in self.BLOCKS: self.out.append('\n\n')
        elif tag in ('literal', 'command', 'function', 'varname', 'type') and not self.pre: self.out.append('`')

    def handle_endtag(self, tag):
        if tag in ('indexterm', 'refmeta'): self.skip -= 1
        elif self.skip: return
        elif re.fullmatch(r'sect\d|refsect\d|chapter|refentry', tag): self.depth -= 1
        elif tag in ('screen', 'programlisting', 'synopsis'): self.pre -= 1; self.out.append('\n```\n')
        elif tag in ('heading', 'refname', 'refpurpose'): self.out.append('\n\n')
        elif tag in ('literal', 'command', 'function', 'varname', 'type') and not self.pre: self.out.append('`')

    def handle_data(self, data):
        if not self.skip: self.out.append(data if self.pre else re.sub(r'\s+', ' ', data))


def docbook(text, fallback):
    text = re.sub(r'<!\[CDATA\[(.*?)\]\]>', lambda m: m[1].replace('&', '&amp;').replace('<', '&lt;'), text, flags=re.S)
    # The parser would leave tags inside of a <title> as they are.
    text = re.sub(r'<(/?)title>', r'<\1heading>', text)
    parser = _DocBook(); parser.feed(re.sub(r'<(\w+)([^<>]*)/>', r'<\1\2></\1>', text))
    return markdown(re.sub(r'\n[ \t]*\n\s*\n', '\n\n', ''.join(parser.out)), fallback)


def mdn(text, fallback):
    """MDN uses macros such as {{jsxref("Array")}} for links."""
    def macro(found):
        words = re.findall(r'"([^"]*)"', found[2])
        return f'`{words[0]}`' if words and re.search(r'(?i)xref|glossary|element|htmlattr', found[1]) else ''
    return markdown(re.sub(r'\{\{\s*([\w-]+)\s*(.*?)\}\}', macro, text), fallback)


def rust_book():
    """Puts the code listings into the pages, without the hidden parts."""
    base = ROOT / 'rust-lang/book'
    def listing(found):
        name, _, anchor = found[1].partition(':')
        path = base / 'src' / name
        if not path.is_file(): return ''
        code = path.read_text()
        if anchor and re.fullmatch(r'\w*[A-Za-z]\w*', anchor):
            part = re.search(rf'ANCHOR: {anchor}\n(.*?)\n[^\n]*ANCHOR_END: {anchor}\b', code, re.S)
            code = part[1] if part else code
        return '\n'.join(l for l in code.split('\n') if 'ANCHOR' not in l).strip()
    convert = lambda text, fallback: markdown(re.sub(r'\{\{#(?:rustdoc_)?include ([^}]+)\}\}', listing, text), fallback)
    return files('rust-lang/book', 'src/*.md', convert=convert)


def riscv(text, fallback):
    text = re.sub(r'(?m)^(={1,6}) (?=\S)', lambda m: '#' * len(m[1]) + ' ', text)
    text = re.sub(r'(?m)^(?:\[\[.*\]\]|\[[\w#%.",= ()-]*\]|={4,}|include::.*|\(\(\(.*\)\)\)|image::.*)$', '', text)
    return markdown(re.sub(r'\b(?:insn|csr|ext|norm):([\w.]+)\[[^\]]*\]', r'`\1`', text), fallback)


def capa():
    base = ROOT / 'mandiant/capa-rules'
    for path in sorted(p for p in base.rglob('*.yml') if '.git' not in str(p.relative_to(base))):
        text = path.read_text(errors='replace').strip()
        title = re.search(r'^\s+name: (.+)$', text, re.M)
        yield Page(title[1] if title else path.stem, f'Rule: https://github.com/mandiant/capa-rules/blob/master/{path.relative_to(base)}\n```yaml\n{text}\n```', changed('mandiant/capa-rules', str(path.relative_to(base))))


def computing():
    repo = 'pwncollege/computing-101'
    for module in sorted((ROOT / repo).glob('*/module.yml')):
        info = yaml.safe_load(module.read_text())
        for challenge in info.get('challenges', []):
            for page in files(repo, f"{module.parent.name}/{challenge.get('id')}/DESCRIPTION.md"):
                yield page._replace(title=f"{info['name']}: {challenge['name']}")


def firmware():
    repo = 'emproof-com/workshop_firmware_reverse_engineering'
    for page, path in zip(files(repo, 'tasks/*/*.md'), sorted((ROOT / repo).glob('tasks/*/*.md'))):
        yield page._replace(title=path.parent.name.replace('_', ' ').capitalize())


def macos_rules():
    base = ROOT / 'usnistgov/macos_security/src/mscp/data/rules'
    for path in sorted(base.rglob('*.y*ml')):
        text = path.read_text()
        # Apple's own descriptions are not under the open license.
        if 'vendor description' in text.lower(): continue
        rule = yaml.safe_load(text)
        macos = (rule.get('platforms') or {}).get('macOS')
        if not macos: continue
        fence = lambda s: '```\n' + str(s).strip() + '\n```'
        out = [str(rule.get('discussion', ''))]
        check = (macos.get('enforcement_info') or {}).get('check') or {}
        fix = (macos.get('enforcement_info') or {}).get('fix') or {}
        if check.get('shell'): out.append('## Check\n\n' + fence(check['shell']))
        if fix.get('shell'): out.append('## Fix\n\n' + fence(fix['shell']))
        if rule.get('mobileconfig_info'): out.append('## Configuration profile\n\n' + fence(yaml.safe_dump(rule['mobileconfig_info'])))
        yield Page(str(rule['title']), '\n\n'.join(out))


def pdf(repo, name, title):
    text = subprocess.run(['pdftotext', '-layout', ROOT / repo / name, '-'], capture_output=True, text=True, check=True).stdout
    # Page numbers and the title repeated on every slide only dilute the text.
    text = re.sub(r'(?m)^ {4,}', '  ', re.sub(r'\n\s*\d+ */ *\d+ *(?=\n)', '\n', text).replace('\f', '\n\n'))
    yield Page(title, text)


@functools.cache
def history(repo):
    """The day of the last change to every file, when the clone has its history."""
    git = lambda *a: subprocess.run(['git', '-C', ROOT / repo, '-c', 'core.quotepath=off', *a], capture_output=True, text=True, errors='replace').stdout
    if git('rev-parse', '--is-shallow-repository').strip() != 'false': return {}
    days, day = {}, None
    for line in git('log', '--format=@%cs', '--name-only', '--no-renames', '--no-merges').split('\n'):
        if re.fullmatch(r'@\d{4}-\d\d-\d\d', line): day = line[1:]
        elif line: days.setdefault(line, day)
    return days


def changed(repo, name, text=''):
    # Microsoft writes the day of the last review in the page.
    day = re.search(r'(?m)^ms\.date:\s*["\']?(\d\d?)/(\d\d?)/(\d{4})', text[:3000])
    return f'{day[3]}-{int(day[1]):02}-{int(day[2]):02}' if day else history(repo).get(name)


def notebooks(repo, glob, skip):
    """Notes and code of Jupyter notebooks, without the output and long data."""
    base = ROOT / repo
    for path in sorted(base.glob(glob)):
        if re.search(skip, path.name): continue
        parts = []
        for cell in json.loads(path.read_text())['cells']:
            text = ''.join(cell['source'])
            if cell['cell_type'] == 'code' and text.strip():
                text = '\n'.join(l if len(l) <= 300 else l[:120] + ' ... (shortened)' for l in text.split('\n'))
                parts.append(f'```python\n{text}\n```')
            elif cell['cell_type'] == 'markdown':
                parts.append(re.sub(r'(?m)^- (toc|badges|categories|comments|image|hide):.*$|[A-Za-z0-9+/=]{400,}', '', text))
        page = markdown('\n\n'.join(parts), path.stem)
        yield page._replace(changed=path.name[:10])


def book(repo, name, heading, courses=()):
    """A PDF with a page for every heading that is not in the table of contents."""
    text = subprocess.run(['pdftotext', '-layout', ROOT / repo / name, '-'], capture_output=True, text=True, check=True).stdout
    title, lines, last, course = None, [], 0, 0
    def page():
        body = re.sub(r'\n{3,}', '\n\n', '\n'.join(lines)).strip()
        return Page(title, body, changed(repo, name))
    for line in text.replace('\f', '\n').split('\n'):
        found = re.match(heading, line)
        number = found and int(re.search(r'\d+', line)[0])
        # The first match can be a line of the table of contents.
        if found and (last or number == 1) and not re.search(r'\d\.\d+\.\d+\s*$', line):
            if title and len(' '.join(lines).split()) >= 15: yield page()
            title, lines = line.strip(), []
            course += number < last
            last = number
            if courses: title = f'{courses[course]}, {title[0].lower()}{title[1:]}'
        elif title and title.count('[') > title.count(']') and line.strip() and not lines:
            title += ' ' + line.strip()  # A long heading goes on in the next line.
        elif not re.fullmatch(r'\s*\d+\s*|Part 1: Goals|\s*(For a complete table of contents|you a brief of each lesson|cover\. https://github).*', line):
            lines.append(re.sub(r'^ {4,}', '', line.rstrip()))
    if title: yield page()


def files(repo, *globs, convert=None, skip=r'(?i)(^|/)(readme|contributing|summary|license|changelog|toc|index|cover|metadata|code_of_conduct|security|releases|style_guide)\.'):
    base = ROOT / repo
    for path in sorted({p for g in globs for p in base.glob(g)}):
        name = str(path.relative_to(base))
        if not path.is_file() or re.search(skip, name): continue
        text = path.read_text(errors='replace')
        read = convert or {'.md': markdown, '.mdx': mdx, '.rst': rst, '.adoc': adoc, '.html': web, '.sgml': docbook}[path.suffix]
        if re.search(r'(?m)^status: deprecated', text[:3000]): continue
        yield read(text, path.stem.replace('-', ' ').replace('_', ' '))._replace(changed=changed(repo, name, text))

def readme(repo, name='README.md'):
    return files(repo, name, skip='$^')


HOME = 'https://github.com/vortexq89/Uncensored-Local-AI-Multiplatform'
GUIDES = pathlib.Path(__file__).resolve().parent / 'guides'


def guide(name):
    """Pages written for this collection: the numbered files in guides/NAME next to this script."""
    for path in sorted((GUIDES / name).glob('[0-9]*.md')):
        yield markdown(path.read_text(), path.stem)


def setext(text, fallback):
    text = re.sub(r'(?m)^(\S.*)\n=+[ \t]*$', r'# \1', text.replace('\\_', '_'))
    return markdown(re.sub(r'(?m)^(\S.*)\n-{3,}[ \t]*$', r'## \1', text), fallback)


def harmony():
    base = ROOT / 'pardeike/harmony/Documentation'
    def include(found):
        path, _, region = found[1].partition('?name=')
        code = (base / 'articles' / path).resolve().read_text(errors='replace')
        if region:
            part = re.search(r'// <' + re.escape(region) + r'>\n(.*?)\n[ \t]*// </' + re.escape(region) + '>', code, re.S)
            code = part[1] if part else ''
        lines = [l for l in code.split('\n') if not re.match(r'\s*// </?\w+>\s*$', l)]
        indent = min((len(l) - len(l.lstrip()) for l in lines if l.strip()), default=0)
        return '```csharp\n' + '\n'.join(l[indent:] for l in lines) + '\n```'
    for path in sorted((base / 'articles').glob('*.md')):
        if path.stem == 'toc': continue
        text = re.sub(r'\[!code-csharp\[[^\]]*\]\(([^)]*)\)\]', include, path.read_text(errors='replace'))
        name = str(path.relative_to(ROOT / 'pardeike/harmony'))
        page = markdown(text, path.stem)
        if path.stem != 'patching' and 'patching' in path.stem: page = page._replace(title=path.stem.replace('-', ' ').capitalize())
        yield page._replace(changed=changed('pardeike/harmony', name, text))


def luajit():
    base = ROOT / 'luajit/luajit'
    for path in sorted(base.glob('doc/*.html')):
        if path.stem in ('contact', 'install'): continue
        text = path.read_text(errors='replace')
        text = re.sub(r'<div id="(?:nav|site|foot)">.*?</div>', '', text, flags=re.S)
        yield web(text, path.stem)._replace(changed=changed('luajit/luajit', str(path.relative_to(base)), text))


def wow_api():
    base = ROOT / 'ketho/vscode-wow-api/Annotations/Core'
    groups = (('', 'Blizzard_APIDocumentationGenerated/*.lua'), ('', 'Data/Wiki.lua'), ('', 'Data/CVar.lua'), ('', 'Data/Enum.lua'),
              ('Widget ', 'Widget/**/*.lua'), ('Lua ', 'Lua/*.lua'), ('', 'ScriptObject/*.lua'))
    for prefix, pattern in groups:
        for path in sorted(base.glob(pattern)):
            text = path.read_text(errors='replace')
            space = re.search(r'(?m)^(C_\w+) = \{\}', text)
            title = prefix + (space[1] if space else {'Wiki': 'Global functions', 'CVar': 'Console variables', 'Enum': 'Enumerations'}.get(path.stem, re.sub(r'(Shared)?Documentation$', '', path.stem)))
            out = []
            for block in re.split(r'\n\s*\n', text):
                lines = [l for l in block.split('\n') if l.strip() and '---@meta' not in l and not l.startswith('---[Documentation]') and l.strip() != '---']
                if not lines: continue
                joined = '\n'.join(lines)
                named = (re.search(r'(?m)^(?:local )?function ([\w.:]+)\(', joined) or re.search(r'(?m)^---@(?:class|enum|alias) ([\w.]+)', joined))
                if not named and all(re.fullmatch(r'[\w.]+ = \{\}', l) for l in lines): continue
                out.append((f'## {named[1]}\n\n' if named else '') + '```lua\n' + joined + '\n```')
            if out: yield Page(title, '\n\n'.join(out), changed('ketho/vscode-wow-api', str(path.relative_to(ROOT / 'ketho/vscode-wow-api')), text))
    events = {}
    for name, payload in re.findall(r'(?m)^---\|"(\w+)"(?: # `([^`]*)`)?', (base / 'Data/Event.lua').read_text()):
        events.setdefault(name.split('_')[0], []).append(f'- {name}' + (f': {payload}' if payload else ''))
    yield Page('Events', 'Frame events and the values each one passes to its handler.\n\n' + '\n\n'.join(f'## {k} events\n\n' + '\n'.join(v) for k, v in sorted(events.items())), changed('ketho/vscode-wow-api', 'Annotations/Core/Data/Event.lua', ''))

def outside_code(text, change):
    parts = re.split(r'(?ms)(^[ \t]*```.*?^[ \t]*```[ \t]*$)', text)
    return ''.join(part if i % 2 else change(part) for i, part in enumerate(parts))


def docfx(repo, *globs):
    """Pages that take their text and code samples from other files."""
    base = ROOT / repo
    for path in sorted({p for g in globs for p in base.glob(g)}):
        def include(found):
            other = (path.parent / found[2]).resolve()
            if not other.is_file(): return ''
            words = other.read_text(errors='replace')
            return words if found[1] == 'INCLUDE' else f'```{other.suffix[1:]}\n{words.strip()}\n```'
        text = re.sub(r'\[!(INCLUDE|code-\w+)\s*\[[^\]]*\]\(([^)?]*)[^)]*\)\]', include, path.read_text(errors='replace'))
        yield markdown(text, path.stem)._replace(changed=changed(repo, str(path.relative_to(base)), text))


ROBLOX = ('code|img|kbd|AlertTitle|Alert|figure|figcaption|GridContainer|Grid|br|TabItem|Tabs|tbody|table|thead|tr|video|Typography|ul|ol|a|b|BaseAccordion|'
          'AccordionSummary|AccordionDetails|div|Chip|Button|p|strong|h[1-6]|source|CardContent|CardMedia|Card|iframe|center|Translation|ColorSwatch|'
          'LuauPlayground|audio|font|blockquote|span|sup|button|StepLabel|Step|BetaAlert|i|u|em')


def flat_tables(part):
    part = re.sub(r'<li\b[^>]*>', '- ', re.sub(r'</t[dh]>', ' | ', re.sub(r'</tr>', '\n', part)))
    return re.sub(r'</?(?:table|thead|tbody|tfoot|tr|td|th|ul|ol|li|colgroup|col)\b[^>]*>', '', part)


def roblox_clean(part):
    return re.sub(r'</?(?:' + ROBLOX + r')\b[^>]*>', '', flat_tables(part))


def roblox_words(text):
    text = re.sub(r'`(?:Class|Datatype|Library|Global|Enum)\.[^`|]*\|([^`]+)`', r'`\1`', text)
    return re.sub(r'`(?:Class|Datatype|Library|Global)\.([^`]+)`', r'`\1`', text)


def roblox_guides():
    base = ROOT / 'roblox/creator-docs/content/en-us'
    folders = ('luau scripting cloud cloud-services players characters input ui physics workspace parts animation sound effects environment '
               'performance-optimization projects studio tutorials chat matchmaking get-started').split()
    for path in sorted(p for f in folders for p in (base / f).rglob('*.md')):
        if path.name == 'mcp.md': continue
        text = outside_code(roblox_words(path.read_text(errors='replace')), roblox_clean)
        name = str(path.relative_to(ROOT / 'roblox/creator-docs'))
        yield markdown(text, path.stem.replace('-', ' '))._replace(changed=changed('roblox/creator-docs', name, text))


def roblox_api():
    base = ROOT / 'roblox/creator-docs/content/en-us/reference/engine'
    def words(value, deeper=''):
        value = outside_code(roblox_words((value or '').strip()), roblox_clean)
        return outside_code(value, lambda part: re.sub(r'(?m)^(#{1,5}) ', r'\1' + deeper + ' ', part)) if deeper else value
    for kind in ('classes', 'datatypes', 'libraries', 'globals', 'enums'):
        for path in sorted((base / kind).glob('*.yaml')):
            data = yaml.load(path.read_text(), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
            out = [words(data.get('description') or data.get('summary'), '#')]
            if data.get('inherits'): out.append('Inherits: ' + ', '.join(data['inherits']))
            if data.get('deprecation_message'): out.append('Deprecated: ' + words(data['deprecation_message']))
            if data.get('items'):
                out.append('\n'.join(f"- {item['name']} ({item.get('value')}): " + ' '.join(words(item.get('summary')).split()) for item in data['items']))
            for group in ('constructors', 'constants', 'properties', 'methods', 'functions', 'events', 'callbacks', 'math_operations'):
                for member in data.get(group) or []:
                    if group == 'math_operations':
                        out.append(f"## {member['type_a']} {member['operation']} {member['type_b']}\n\nReturns {member['return_type']}. " + words(member.get('summary')))
                        continue
                    line = member['name']
                    if 'parameters' in member:
                        line += '(' + ', '.join(f"{a['name']}: {a.get('type')}" + (f" = {a['default']}" if a.get('default') not in (None, '') else '') for a in member['parameters'] or []) + ')'
                    result = [r.get('type') for r in member.get('returns') or [] if r.get('type')]
                    if result or member.get('type'): line += ': ' + (', '.join(result) or str(member.get('type')))
                    notes = [f'`{line}`']
                    safe = member.get('security')
                    safe = ', '.join(f'{k} {v}' for k, v in safe.items() if v != 'None') if isinstance(safe, dict) else ('' if safe in (None, 'None') else str(safe))
                    if safe: notes.append('Security: ' + safe + '.')
                    if member.get('tags'): notes.append('Tags: ' + ', '.join(member['tags']) + '.')
                    if member.get('deprecation_message'):
                        out.append(f"## {member['name']} (deprecated)\n\n" + ' '.join(notes) + '\n\n' + words(member['deprecation_message']))
                        continue
                    for a in member.get('parameters') or []:
                        if (a.get('summary') or '').strip(): notes.append(f"- {a['name']}: " + ' '.join(words(a['summary']).split()))
                    for r in member.get('returns') or []:
                        if (r.get('summary') or '').strip(): notes.append('- Returns: ' + ' '.join(words(r['summary']).split()))
                    out.append(f"## {member['name']}\n\n" + '\n'.join(notes) + '\n\n' + words(member.get('description') or member.get('summary'), '##'))
            name = str(path.relative_to(ROOT / 'roblox/creator-docs'))
            yield Page(data['name'] + (' (enum)' if kind == 'enums' else ''), '\n\n'.join(o for o in out if o), changed('roblox/creator-docs', name, ''))


def mdx(text, fallback):
    def clean(part):
        return re.sub(r'</?[A-Z][\w.]*\b[^>]*>', '', re.sub(r'(?m)^(?:import|export) .*$', '', flat_tables(part)))
    return markdown(outside_code(text, clean), fallback)


def hugo(text, fallback):
    return markdown(re.sub(r'\{\{[<%].*?[>%]\}\}', '', text, flags=re.S), fallback)


def attack():
    clean = lambda s: re.sub(r'\(Citation: [^)]*\)', '', re.sub(r'</?code>', '`', s or '')).strip()
    for domain in ('enterprise', 'mobile'):
        data = json.loads((ROOT / f'mitre-attack/attack-stix-data/{domain}-attack/{domain}-attack.json').read_text())['objects']
        live = {o['id']: o for o in data if not o.get('revoked') and not o.get('x_mitre_deprecated')}
        ident = lambda o: next((r['external_id'] for r in o.get('external_references', []) if r['source_name'].startswith('mitre')), '')
        label = lambda o: f"{o['name']} ({ident(o)})"
        links = collections.defaultdict(list)
        for o in live.values():
            if o['type'] == 'relationship' and o['source_ref'] in live and o['target_ref'] in live:
                links[o['target_ref']].append(o); links[o['source_ref']].append(o)
        analytics = {k: o for k, o in live.items() if o['type'] == 'x-mitre-analytic'}
        for o in sorted((o for o in live.values() if o['type'] in ('attack-pattern', 'malware', 'tool', 'intrusion-set', 'course-of-action')), key=ident):
            out = [clean(o.get('description'))]
            if o.get('x_mitre_platforms'): out.append('Platforms: ' + ', '.join(o['x_mitre_platforms']))
            if o.get('aliases') or o.get('x_mitre_aliases'): out.append('Also known as: ' + ', '.join(o.get('aliases') or o['x_mitre_aliases']))
            if o.get('kill_chain_phases'): out.append('Tactics: ' + ', '.join(k['phase_name'].replace('-', ' ') for k in o['kill_chain_phases']))
            if o.get('x_mitre_detection'): out.append('## Detection\n\n' + clean(o['x_mitre_detection']))
            uses, mitigations, detects = [], [], []
            for r in links[o['id']]:
                other = live[r['source_ref'] if r['target_ref'] == o['id'] else r['target_ref']]
                text = clean(r.get('description'))
                if r['relationship_type'] == 'mitigates': mitigations.append(f'- {label(other)}: {text}')
                elif r['relationship_type'] == 'uses' and r['source_ref'] == o['id']: uses.append(f'- {label(other)}: {text}')
                elif r['relationship_type'] == 'detects' and r['target_ref'] == o['id']:
                    detects.append('- ' + other['name'] + ''.join('\n  - ' + clean(analytics[a].get('description')) for a in other.get('x_mitre_analytic_refs', []) if a in analytics))
            if detects: out.append('## Detection\n\n' + '\n'.join(detects))
            if mitigations: out.append('## Mitigations\n\n' + '\n'.join(sorted(mitigations)))
            if uses: out.append('## Uses\n\n' + '\n'.join(sorted(uses)))
            yield Page(label(o), '\n\n'.join(p for p in out if p))


def sigma():
    base = ROOT / 'sigmahq/sigma'
    for path in sorted(p for d in ('rules', 'rules-emerging-threats', 'rules-threat-hunting') for p in (base / d).rglob('*.yml')):
        text = path.read_text(errors='replace').strip()
        title = re.search(r'^title: (.+)$', text, re.M)
        # Whole rules, because the license asks to keep the author.
        yield Page(title[1] if title else path.stem, f'Rule: https://github.com/SigmaHQ/sigma/blob/master/{path.relative_to(base)}\n```yaml\n{text}\n```')


BY_SA = 'CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/'
BY = 'CC BY 4.0, https://creativecommons.org/licenses/by/4.0/'
APACHE = 'Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0'
MASTG = ('OWASP MASTG', 'owasp/mastg', 'The OWASP Foundation', BY_SA)

PACKS = {
    'reverse-engineering': ('Reverse engineering', [
        # Courses and walkthroughs
        ('Reversing for Everyone (course)', 'mytechnotalent/reverse-engineering-tutorial', 'Kevin Thomas', APACHE, lambda: book('mytechnotalent/reverse-engineering-tutorial', 'reversing-for-everyone.pdf', r' {4,}Part \d+ ?[:\u2013-] ?\S', ('x86', 'ARM 32-bit 1', 'ARM 32-bit 2', 'x64', 'ARM 64-bit', 'Raspberry Pi Pico'))),
        ('Embedded Hacking (course)', 'mytechnotalent/embedded-hacking', 'Kevin Thomas', APACHE, lambda: files('mytechnotalent/embedded-hacking', 'WEEK*/*.md')),
        ('Hacking Windows (course)', 'mytechnotalent/hacking-windows', 'Kevin Thomas', APACHE, lambda: book('mytechnotalent/hacking-windows', 'Hacking_Windows.pdf', r' {4,}Chapter \d+: \S')),
        ('Computing 101 (assembly course)', 'pwncollege/computing-101', 'pwn.college', 'BSD 2-Clause, text below', computing),
        ('Firmware workshop', 'emproof-com/workshop_firmware_reverse_engineering', 'emproof', 'GPL 2.0, text below', firmware),
        ('Time travel debugging (FLARE)', 'mandiant/flare-learning-hub', 'Mandiant', APACHE, lambda: files('mandiant/flare-learning-hub', 'ttd/README.md', 'macc/README.md', skip='$^')),
        ('Malware analysis notes (OALABS)', 'oalabs/research', 'OALABS', APACHE, lambda: notebooks('oalabs/research', '_notebooks/*.ipynb', 'spectre-ops|2026-06-16-compromised')),
        ('Testing handbook', 'trailofbits/testing-handbook', 'Trail of Bits', BY, lambda: files('trailofbits/testing-handbook', 'content/docs/fuzzing/**/*.md', 'content/docs/static-analysis/**/*.md', 'content/docs/languages/**/*.md', skip=r'(?i)resources|template')),
        # Tools and references
        (*MASTG, lambda: files('owasp/mastg', 'Document/0x04*.md', 'Document/0x05*.md', 'Document/0x06*.md', 'techniques/**/*.md', 'knowledge/**/*.md', 'tools/**/*.md', 'best-practices/*.md')),
        ('radare2 book', 'radareorg/radare2-book', 'The radare2 book authors', BY_SA, lambda: files('radareorg/radare2-book', 'src/**/*.md')),
        ('Ghidra', 'nationalsecurityagency/ghidra', 'National Security Agency', APACHE, lambda: itertools.chain(pdf('nationalsecurityagency/ghidra', 'GhidraDocs/GhidraClass/Advanced/improvingDisassemblyAndDecompilation.pdf', 'Improving disassembly and decompilation'), files('nationalsecurityagency/ghidra', 'GhidraDocs/languages/**/*.md', 'GhidraDocs/GhidraClass/Debugger/*.md', 'GhidraDocs/GhidraClass/**/*withNotes.html', 'GhidraDocs/GhidraClass/Intermediate/*.html', 'GhidraDocs/GhidraClass/Advanced/*.html', 'GhidraDocs/GhidraClass/AdvancedDevelopment/*.html', 'GhidraDocs/GhidraClass/BSim/*.md', 'GhidraDocs/CheatSheet.html'))),
        ('WinDbg', 'microsoftdocs/windows-driver-docs', 'Microsoft', BY, lambda: files('microsoftdocs/windows-driver-docs', 'windows-driver-docs-pr/debugger/**/*.md')),
        ('angr', 'angr/angr', 'The Regents of the University of California and others', 'BSD 2-Clause, text below', lambda: files('angr/angr', 'docs/**/*.md', 'docs/**/*.rst')),
        ('Frida', 'frida/frida-website', 'Ole André Vadla Ravnås and others', 'MIT, text below', lambda: files('frida/frida-website', '_i18n/en/_docs/**/*.md')),
        ('OWASP FSTM (firmware)', 'scriptingxss/owasp-fstm', 'Aaron Guzman and the OWASP Foundation', BY_SA, lambda: files('scriptingxss/owasp-fstm', '*.md', skip=r'(?i)contributing|license|summary')),
        ('x64dbg', 'x64dbg/docs', 'x64dbg', 'MIT, text below', lambda: files('x64dbg/docs', 'commands/**/*.md', 'commands/**/*.rst', 'introduction/*', 'gui/**/*.md', 'gui/**/*.rst', 'developers/**/*.md', 'developers/**/*.rst')),
        ('Rizin book', 'rizinorg/book', 'The Rizin book authors', BY, lambda: files('rizinorg/book', 'src/**/*.md')),
        ('Binary Ninja', 'vector35/binaryninja-api', 'Vector 35 Inc', 'MIT, text below', lambda: files('vector35/binaryninja-api', 'docs/getting-started.md', 'docs/guide/**/*.md', 'docs/dev/*.md', skip=r'(?i)enterprise|themes|documentation')),
        ('GEF', 'hugsy/gef', 'crazy rabbidz', 'MIT, text below', lambda: files('hugsy/gef', 'docs/commands/*.md', 'docs/functions/*.md', 'docs/config.md', 'docs/faq.md', 'docs/api.md')),
        ('jadx', 'skylot/jadx', 'skylot', APACHE, lambda: files('skylot/jadx', 'README.md', skip='$^')),
        ('capa', 'mandiant/capa', 'Mandiant', APACHE, lambda: files('mandiant/capa', 'doc/*.md', skip='release')),
        ('FLOSS', 'mandiant/flare-floss', 'Mandiant', APACHE, lambda: files('mandiant/flare-floss', 'doc/*.md', skip='test')),
        ('Go internals', 'golang/go', 'The Go Authors', 'BSD 3-Clause, text below', lambda: files('golang/go', 'doc/godebug.md', 'src/cmd/compile/abi-internal.md', 'src/cmd/compile/internal/ssa/README.md', 'src/runtime/HACKING.md', skip='$^')),
        ('Delve (Go debugger)', 'go-delve/delve', 'Derek Parker and contributors', 'MIT, text below', lambda: files('go-delve/delve', 'Documentation/cli/*.md', 'Documentation/usage/*.md', 'Documentation/api/*.md', 'Documentation/faq.md', skip=r'(?i)/readme')),
        ('binwalk (firmware)', 'refirmlabs/binwalk', 'ReFirmLabs', 'MIT, text below', lambda: files('refirmlabs/binwalk', 'README.md', skip='$^')),
        ('unsquashfs and mksquashfs', 'plougher/squashfs-tools', 'Phillip Lougher', 'GPL 2.0, text below', lambda: files('plougher/squashfs-tools', 'Documentation/4.7.3/USAGE*.md', 'Documentation/4.7.3/README.md')),
        ('UBI Reader (firmware)', 'onekey-sec/ubi_reader', 'Jason Pruitt and contributors', 'GPL 3.0, https://www.gnu.org/licenses/gpl-3.0.txt', lambda: files('onekey-sec/ubi_reader', 'README.md', skip='$^')),
        ('GoReSym (Go programs)', 'mandiant/goresym', 'Mandiant', 'MIT, text below', lambda: files('mandiant/goresym', 'README.md', skip='$^')),
        ('Speakeasy', 'mandiant/speakeasy', 'FireEye, Inc.', 'MIT, text below', lambda: files('mandiant/speakeasy', 'doc/*.md')),
        ('unblob (firmware extraction)', 'onekey-sec/unblob', 'ONEKEY GmbH', 'MIT, text below', lambda: files('onekey-sec/unblob', 'docs/*.md', skip='privacy|support|index')),
        ('Time travel debugging API', 'microsoft/windbg-samples', 'Microsoft', 'MIT, text below', lambda: files('microsoft/windbg-samples', 'TTD/docs/**/*.md')),
        ('Arm ABI', 'arm-software/abi-aa', 'Arm Limited and its affiliates', BY_SA, lambda: files('arm-software/abi-aa', 'aapcs32/*.rst', 'aapcs64/*.rst', 'aaelf32/*.rst', 'aaelf64/*.rst', 'cppabi64/*.rst', 'ehabi32/*.rst', 'pauthabielf64/*.rst', 'sysvabi64/*.rst')),
        ('LIEF (executable formats)', 'lief-project/lief', 'Romain Thomas and others', APACHE, lambda: files('lief-project/lief', 'doc/sphinx/formats/**/*.rst', 'doc/sphinx/formats/**/*.md', 'doc/sphinx/extended/**/*.rst', 'doc/sphinx/extended/**/*.md', 'doc/sphinx/tutorials/*.md')),
        ('YARA', 'virustotal/yara', 'The YARA Authors', 'BSD 3-Clause, text below', lambda: files('virustotal/yara', 'docs/**/*.rst')),
        ('pwndbg', 'pwndbg/pwndbg', "Dominik Czarnota and others", 'MIT, text below', lambda: files('pwndbg/pwndbg', 'docs/commands/**/*.md', 'docs/tutorials/**/*.md', 'docs/features/**/*.md')),
        ('RISC-V instruction set', 'riscv/riscv-isa-manual', 'RISC-V International and contributors', BY, lambda: files('riscv/riscv-isa-manual', 'src/unpriv/*.adoc', 'src/priv/*.adoc', 'src/debug-trace/**/*.adoc', convert=riscv)),
        ('capa rule (program capabilities)', 'mandiant/capa-rules', 'Mandiant and the authors named in each rule', APACHE, capa),
        ('MITRE MBC (malware behavior)', 'mbcproject/mbc-markdown', 'The MITRE Corporation', 'MBC terms of use, text below', lambda: files('mbcproject/mbc-markdown', '*/**/*.md', 'mbc_summary.md', skip=r'(?i)(^|/)readme|ynews|yvisual|yfaq')),
    ]),
    'security': ('Cybersecurity: attack, defense and detection', [
        ('MITRE ATT&CK', 'mitre-attack/attack-stix-data', 'The MITRE Corporation', 'ATT&CK terms of use, text below', attack),
        ('OWASP WSTG', 'owasp/wstg', 'The OWASP Foundation', BY_SA, lambda: files('owasp/wstg', 'document/**/*.md')),
        ('OWASP Cheat Sheet', 'owasp/cheatsheetseries', 'The OWASP Foundation', BY_SA, lambda: files('owasp/cheatsheetseries', 'cheatsheets/*.md')),
        ('OWASP ASVS', 'owasp/asvs', 'The OWASP Foundation', BY_SA, lambda: files('owasp/asvs', '5.0/en/0x1*.md', '5.0/en/0x2*.md', '5.0/en/0x9[023]*.md')),
        ('OWASP API Security', 'owasp/api-security', 'The OWASP Foundation', BY_SA, lambda: files('owasp/api-security', 'editions/2023/en/0x*.md', skip=r'(?i)(about-owasp|foreword|acknowledg|release-notes|toc)')),
        ('Sigma detection rule', 'sigmahq/sigma', 'the author named in each rule', 'Detection Rule License 1.1, https://github.com/SigmaHQ/Detection-Rule-License', sigma),
    ]),
    'linux': ('Linux internals', [
        ('Linux kernel', 'torvalds/linux', 'The Linux kernel authors', 'GPL 2.0, text below', lambda: files('torvalds/linux', 'Documentation/**/*.rst', skip=r'/(index|translations)')),
    ]),
    'windows': ('Windows internals', [
        ('Win32', 'microsoftdocs/win32', 'Microsoft', BY, lambda: files('microsoftdocs/win32', 'desktop-src/**/*.md')),
        ('Sysinternals', 'microsoftdocs/sysinternals', 'Microsoft', BY, lambda: files('microsoftdocs/sysinternals', 'sysinternals/**/*.md', skip=r'(?i)(^|/)(index|toc|license|community|announce)')),
    ]),
    'macos': ('macOS internals and security', [
        ('Asahi Linux (Apple Silicon)', 'asahilinux/docs', 'The Asahi Linux contributors', 'CC BY 3.0, https://creativecommons.org/licenses/by/3.0/', lambda: files('asahilinux/docs', 'docs/hw/**/*.md', 'docs/fw/**/*.md', 'docs/platform/**/*.md', skip=r'(?i)(^|/)(index|readme|feature-support)')),
        ('XNU kernel', 'apple-oss-distributions/xnu', 'Apple Inc.', 'Apple Public Source License 2.0, text below', lambda: files('apple-oss-distributions/xnu', 'doc/**/*.md')),
        ('macOS Security Compliance Project', 'usnistgov/macos_security', 'NIST and contributors', BY, macos_rules),
        ('Santa', 'northpolesec/santa', 'North Pole Security and Google', APACHE, lambda: files('northpolesec/santa', 'docs/docs/**/*.md')),
        ('macOS Security and Privacy Guide', 'drduh/macos-security-and-privacy-guide', 'drduh', 'MIT, text below', lambda: files('drduh/macos-security-and-privacy-guide', 'README.md', skip='$^')),
    ]),
    'networking': ('Computer networking and protocols', [
        ('Computer Networking: Principles, Protocols and Practice', 'cnp3/ebook', 'Olivier Bonaventure', 'CC BY-SA 3.0, https://creativecommons.org/licenses/by-sa/3.0/', lambda: files('cnp3/ebook', 'principles/*.rst', 'protocols/*.rst')),
        ('Wireshark User Guide', 'wireshark/wireshark', 'Wireshark contributors', 'GPL 2.0, text below', lambda: files('wireshark/wireshark', 'doc/wsug_src/wsug_*.adoc')),
        ('CoreDNS (DNS server)', 'coredns/coredns', 'The CoreDNS Authors', APACHE, lambda: files('coredns/coredns', 'plugin/*/README.md', skip='$^')),
    ]),
    'api': ('APIs: REST, OpenAPI, gRPC and GraphQL', [
        ('OpenAPI Specification', 'oai/openapi-specification', 'The Linux Foundation', APACHE, lambda: files('oai/openapi-specification', 'versions/3.0.4.md', 'versions/3.1.2.md', 'versions/3.2.1.md', skip='$^')),
        ('gRPC', 'grpc/grpc.io', 'The gRPC Authors', BY, lambda: files('grpc/grpc.io', 'content/en/docs/what-is-grpc/*.md', 'content/en/docs/guides/*.md', skip=r'(?i)_index')),
        ('GraphQL specification', 'graphql/graphql-spec', 'the GraphQL contributors', 'Open Web Foundation Agreement 1.0, https://www.openwebfoundation.org/the-agreements', lambda: files('graphql/graphql-spec', 'spec/*.md', skip=r'(?i)appendix|grammar|notation')),
        ('mitmproxy (inspecting and changing HTTPS traffic)', 'mitmproxy/mitmproxy', 'Aldo Cortesi and the mitmproxy contributors', 'MIT, text below', lambda: files('mitmproxy/mitmproxy', 'docs/src/content/**/*.md', convert=hugo, skip=r'(/api/|_index)')),
    ]),
    'games': ('Game reverse engineering, emulation and console hardware', [
        ('Pan Docs (Game Boy hardware)', 'gbdev/pandocs', 'gbdev contributors', 'CC0 1.0 (public domain), https://creativecommons.org/publicdomain/zero/1.0/', lambda: files('gbdev/pandocs', 'src/*.md', skip=r'(?i)(^|/)(404|About|Authors|History|SUMMARY|index)')),
        ('MAME (arcade emulator)', 'mamedev/mame', 'MAMEdev', 'GPL 2.0, text below', lambda: files('mamedev/mame', 'docs/source/debugger/*.rst', 'docs/source/tools/*.rst', 'docs/source/techspecs/*.rst', skip=r'(?i)/index')),
        ('libretro and RetroArch', 'libretro/docs', 'libretro', 'MIT, text below', lambda: files('libretro/docs', 'docs/development/*.md', 'docs/development/cores/*.md', 'docs/guides/*.md', skip=r'(?i)bounties|licenses|coding-standards')),
    ]),
    'game-modding': ('Game hacking, modding, scripting and automation', [
        ('Game Hacking Academy', 'gamehackingacademy/gamehackingacademy.github.io', 'attilathedud', APACHE, lambda: files('gamehackingacademy/gamehackingacademy.github.io', '_pages/*/*.md')),
        ('UE4SS (Lua scripting for Unreal Engine games)', 'ue4ss-re/re-ue4ss', 'Narknon and the UE4SS contributors', 'MIT, text below', lambda: files('ue4ss-re/re-ue4ss', 'docs/**/*.md', skip=r'(?i)(^|/)(summary|contributing|devlogs|readme)')),
        ('Harmony (patching .NET and Unity methods at runtime)', 'pardeike/harmony', 'Andreas Pardeike', 'MIT, text below', harmony),
        ('Reloaded-II (mod loader)', 'reloaded-project/reloaded-ii', 'Sewer56', 'GPL 3.0, text below', lambda: files('reloaded-project/reloaded-ii', 'docs/**/*.md', skip=r'(?i)(^|/)(contributing|localizing|building|linuxsetup|nugetsources|index)')),
        ('Reloaded.Hooks (function hooking for .NET)', 'reloaded-project/reloaded.hooks', 'Sewer56', 'LGPL 3.0, text below', lambda: files('reloaded-project/reloaded.hooks', 'docs/*.md', skip=r'(?i)(^|/)(index|benchmarks)')),
        ('Microsoft Detours (function interception)', 'microsoft/detours.wiki', 'Microsoft Corporation', 'MIT, text below', lambda: files('microsoft/detours.wiki', '*.md', convert=setext, skip=r'^_')),
        ('MinHook (API hooking library)', 'tsudakageyu/minhook', 'Tsuda Kageyu', 'BSD 2-Clause, text below', lambda: readme('tsudakageyu/minhook')),
        ('SafetyHook (hooking library)', 'cursey/safetyhook', 'cursey', 'Boost Software License 1.0, text below', lambda: readme('cursey/safetyhook')),
        ('PolyHook 2 (hooking library)', 'stevemk14ebr/polyhook_2_0', 'Stephen Eckels', 'MIT, text below', lambda: readme('stevemk14ebr/polyhook_2_0')),
        ('ReClass.NET (memory structure viewer)', 'reclassnet/reclass.net', 'the ReClass.NET authors', 'MIT, text below', lambda: readme('reclassnet/reclass.net')),
        ('scanmem and GameConqueror (memory scanner)', 'scanmem/scanmem', 'the scanmem authors', 'GPL 3.0, text below', lambda: readme('scanmem/scanmem')),
        ('Il2CppDumper (Unity IL2CPP)', 'perfare/il2cppdumper', 'Perfare', 'MIT, text below', lambda: readme('perfare/il2cppdumper')),
        ('MelonLoader (Unity mod loader)', 'lavagang/melonloader', 'Lava Gang', APACHE, lambda: readme('lavagang/melonloader')),
        ('REFramework (scripting for RE Engine games)', 'praydog/reframework', 'praydog', 'MIT, text below', lambda: readme('praydog/reframework')),
        ('Il2CppInterop (Unity IL2CPP from .NET)', 'bepinex/il2cppinterop', 'the BepInEx team', 'LGPL 3.0, text below', lambda: files('bepinex/il2cppinterop', 'README.md', 'Documentation/*.md', skip='$^')),
        ('Cpp2IL (Unity IL2CPP)', 'samboycoding/cpp2il', 'Sam Byass', 'MIT, text below', lambda: files('samboycoding/cpp2il', 'README.md', 'docs/*.md', 'LibCpp2IL/README.md', skip='$^')),
        ('Godot RE Tools', 'gdretools/gdsdecomp', 'bruvzg and the GDRE Tools contributors', 'MIT, text below', lambda: readme('gdretools/gdsdecomp')),
        ('decomp-toolkit (GameCube and Wii decompilation)', 'encounter/decomp-toolkit', 'Luke Street', APACHE, lambda: files('encounter/decomp-toolkit', 'README.md', 'docs/*.md', skip='$^')),
        ('splat (splitting console game binaries)', 'ethteck/splat', 'Ethan Roseman', 'MIT, text below', lambda: files('ethteck/splat', 'README.md', 'docs/*.md', skip='$^')),
        ('Recast and Detour (navigation meshes)', 'recastnavigation/recastnavigation', 'Mikko Mononen', 'zlib license, text below', lambda: files('recastnavigation/recastnavigation', 'README.md', 'Docs/_*.md', skip='Roadmap')),
        ('Lua 5.1', 'luadist/lua', 'Lua.org, PUC-Rio', 'MIT, text below', lambda: files('luadist/lua', 'doc/manual.html', skip='$^')),
        ('LuaJIT', 'luajit/luajit', 'Mike Pall', 'MIT, text below', luajit),
        ('PyAutoGUI (mouse, keyboard and screen automation)', 'asweigart/pyautogui', 'Al Sweigart', 'BSD 3-Clause, text below', lambda: files('asweigart/pyautogui', 'docs/*.rst', skip=r'(?i)(^|/)(index|roadmap|tests)\.')),
        ('Airtest (image-based automation for games and apps)', 'airtestproject/airtest', 'NetEase', APACHE, lambda: files('airtestproject/airtest', 'README.md', 'docs/README_MORE.rst', 'docs/wiki/**/*.md', skip=r'_zh\.')),
        ('Poco (UI automation for game engines)', 'airtestproject/poco', 'NetEase', APACHE, lambda: files('airtestproject/poco', 'README.rst', 'doc/**/*.rst', skip=r'(?i)(netease-internal|/index\.)')),
        ('MaaFramework (automation by image recognition)', 'maaxyz/maaframework', 'MaaXYZ', 'LGPL 3.0, text below', lambda: files('maaxyz/maaframework', 'docs/en_us/**/*.md', skip='$^')),
    ]),
    'game-methods': ('How game tools work: the methods, at reverse engineering level', [
        ('Game tool methods', 'guides/game-methods', 'VortexQ8', BY, lambda: guide('game-methods')),
    ]),
    'minecraft': ('Minecraft add-ons, mods, servers, commands and bots', [
        ('Minecraft Creator (Bedrock add-ons, commands and scripting)', 'microsoftdocs/minecraft-creator', 'Microsoft Corporation', BY, lambda: files('microsoftdocs/minecraft-creator', 'creator/Documents/**/*.md', 'creator/Commands/**/*.md', 'creator/ScriptAPI/minecraft/server/**/*.md', convert=mdx, skip=r'(?i)(^|/)(toc|index|readme)\.')),
        ('NeoForge (Java Edition mods)', 'neoforged/documentation', 'the NeoForged project', 'MIT, text below', lambda: files('neoforged/documentation', 'docs/**/*.md', 'docs/**/*.mdx', convert=mdx, skip=r'(?i)(^|/)(contributing|readme)\.')),
        ('Paper, Folia and Velocity (servers and plugins)', 'papermc/docs', 'PaperMC', 'BSD 2-Clause, text below', lambda: files('papermc/docs', 'src/content/docs/paper/**/*.md*', 'src/content/docs/folia/**/*.md*', 'src/content/docs/velocity/dev/**/*.md*', skip='$^')),
        ('Mineflayer (bots that play over the network)', 'prismarinejs/mineflayer', 'Andrew Kelley and the PrismarineJS contributors', 'MIT, text below', lambda: files('prismarinejs/mineflayer', 'docs/*.md', skip=r'(?i)(history|contribut|readme|_sidebar)')),
        ('Baritone (pathfinding bot)', 'cabaletta/baritone', 'the Baritone contributors', 'LGPL 3.0, text below', lambda: files('cabaletta/baritone', 'README.md', 'USAGE.md', 'FEATURES.md', 'SETUP.md', 'INSTALL.md', skip='$^')),
    ]),
    'roblox': ('Roblox scripting, Luau and the engine API', [
        ('Roblox Creator Docs', 'roblox/creator-docs', 'Roblox Corporation', BY, roblox_guides),
        ('Roblox engine API', 'roblox/creator-docs', 'Roblox Corporation', BY, roblox_api),
        ('Luau', 'luau-lang/site', 'Roblox Corporation', 'MIT, text below', lambda: files('luau-lang/site', 'src/content/docs/**/*.md', skip=r'(?i)(^|/)(brand|index)\.')),
    ]),
    'game-scripting': ('Plugin and scripting APIs of popular games', [
        ('Dalamud (Final Fantasy XIV plugins)', 'goatcorp/dalamud-docs', 'Goat Systems Interactive', 'MIT, text below', lambda: files('goatcorp/dalamud-docs', 'docs/**/*.md', 'docs/**/*.mdx', skip=r'(?i)(code-of-conduct|/index\.)')),
        ('FFXIVClientStructs (Final Fantasy XIV client structures)', 'aers/ffxivclientstructs', 'aers', 'MIT, text below', lambda: readme('aers/ffxivclientstructs')),
        ('CounterStrikeSharp (Counter-Strike 2 server plugins)', 'roflmuffin/counterstrikesharp', 'Roflmuffin', 'GPL 3.0, text below', lambda: docfx('roflmuffin/counterstrikesharp', 'docfx/docs/**/*.md', 'docfx/examples/*.md')),
        ('Source 2 Viewer (files of Counter-Strike 2, Dota 2 and Deadlock)', 'valveresourceformat/valveresourceformat', 'ValveResourceFormat Contributors', 'MIT, text below', lambda: files('valveresourceformat/valveresourceformat', 'docs/**/*.md', skip=r'(?i)(privacy|contributing|screenshots|reporting|mcp-server|/index\.)')),
        ('tModLoader (Terraria mods)', 'tmodloader/tmodloader.wiki', 'tModLoader Team', 'MIT, text below', lambda: files('tmodloader/tmodloader.wiki', '*.md', skip=r'(?i)^(_|home|licensing)')),
        ('SMAPI (Stardew Valley mods)', 'pathoschild/smapi', 'Pathoschild', 'LGPL 3.0, text below', lambda: files('pathoschild/smapi', 'docs/technical/*.md', 'docs/mod-build-config.md', skip='release-notes')),
        ('redscript (Cyberpunk 2077 scripts)', 'jac3km4/redscript', 'jac3km4', 'MIT, text below', lambda: files('jac3km4/redscript', 'README.md', 'docs/*.md', 'docs/types/*.md', skip=r'(?i)(future-work|investigations)')),
        ('EVE Online API (ESI)', 'esi/esi-docs', 'CCP hf.', 'MIT, text below', lambda: files('esi/esi-docs', 'docs/services/**/*.md', 'docs/guides/**/*.md', skip='$^')),
        ('ArchiSteamFarm (Steam automation)', 'justarchinet/archisteamfarm.wiki', 'JustArchiNET', APACHE, lambda: files('justarchinet/archisteamfarm.wiki', '*.md', skip=r'(?i)^(_|home|license|localization|third-party)')),
    ]),
    'wow-api': ('World of Warcraft addon API and interface programming', [
        ('Warcraft Wiki', 'warcraft.wiki.gg', 'the Warcraft Wiki contributors', BY_SA, wiki),
        ('WoW API', 'ketho/vscode-wow-api', 'Ketho', 'MIT, text below', wow_api),
    ]),
    'programming': ('Programming languages, databases and version control', [
        ('Python', 'python/cpython', 'Python Software Foundation', 'PSF License, text below', lambda: files('python/cpython', 'Doc/tutorial/*.rst', 'Doc/library/*.rst', 'Doc/reference/*.rst', 'Doc/howto/*.rst')),
        ('Rust book', 'rust-lang/book', 'The Rust Project Developers', 'MIT, text below', rust_book),
        ('Rust reference', 'rust-lang/reference', 'The Rust Project Developers', 'MIT, text below', lambda: files('rust-lang/reference', 'src/**/*.md')),
        ('Go', 'golang/website', 'The Go Authors', 'BSD 3-Clause, text below', lambda: files('golang/website', '_content/doc/**/*.md', '_content/doc/**/*.html', '_content/ref/*.md', skip=r'(?i)/(index|toc|conduct|copyright|contrib|gccgo|devel/|docs\.md|default|cmd|editors|go1\.\d)')),
        ('Kotlin', 'jetbrains/kotlin-web-site', 'JetBrains and contributors', APACHE, lambda: files('jetbrains/kotlin-web-site', 'docs/topics/**/*.md', skip=r'(?i)/(whatsnew|releases|slack-code|.*code-of-conduct|contribute)')),
        ('Dart', 'dart-lang/site-www', 'The Dart project authors', BY + ', code BSD 3-Clause, text below', lambda: files('dart-lang/site-www', 'src/content/**/*.md')),
        ('TypeScript', 'microsoft/typescript-website', 'Microsoft', BY, lambda: files('microsoft/typescript-website', 'packages/documentation/copy/en/**/*.md')),
        ('PowerShell', 'microsoftdocs/powershell-docs', 'Microsoft', BY, lambda: files('microsoftdocs/powershell-docs', 'reference/docs-conceptual/learn/**/*.md', 'reference/7.6/**/*.md')),
        ('PostgreSQL', 'postgres/postgres', 'PostgreSQL Global Development Group', 'PostgreSQL License, text below', lambda: files('postgres/postgres', 'doc/src/sgml/**/*.sgml', skip=r'(?i)/(appendix-obsolete|release|legal|biblio|filelist|postgres|bookindex|acronyms|glossary|contacts|errcodes)[^/]*$')),
        ('Git', 'git/git', 'The Git authors', 'GPL 2.0, text below', lambda: files('git/git', 'Documentation/git*.adoc', 'Documentation/config/*.adoc', 'Documentation/howto/*.adoc', 'Documentation/technical/*.adoc')),
    ]),
    'web': ('Web development: HTML, CSS and JavaScript', [
        ('MDN Web Docs', 'mdn/content', 'Mozilla Contributors', 'CC BY-SA 2.5, https://creativecommons.org/licenses/by-sa/2.5/', lambda: files('mdn/content', 'files/en-us/**/*.md', convert=mdn, skip='$^')),
    ]),
}
TERMS = {
    'neoforged/documentation': 'LICENSE', 'papermc/docs': 'LICENSE', 'prismarinejs/mineflayer': 'LICENSE', 'cabaletta/baritone': 'LICENSE',
    'luau-lang/site': 'LICENSE.md', 'goatcorp/dalamud-docs': 'LICENSE', 'aers/ffxivclientstructs': 'LICENSE', 'roflmuffin/counterstrikesharp': 'LICENSE',
    'valveresourceformat/valveresourceformat': 'LICENSE', 'tmodloader/tmodloader.wiki': '../tmodloader/LICENSE', 'pathoschild/smapi': 'LICENSE.txt',
    'jac3km4/redscript': 'LICENSE', 'esi/esi-docs': 'LICENSE', 'bepinex/il2cppinterop': 'LICENSE', 'samboycoding/cpp2il': 'LICENSE',
    'gdretools/gdsdecomp': 'LICENSE', 'ethteck/splat': 'LICENSE', 'recastnavigation/recastnavigation': 'License.txt', 'mitmproxy/mitmproxy': 'LICENSE',
    'ue4ss-re/re-ue4ss': 'LICENSE', 'pardeike/harmony': 'LICENSE', 'reloaded-project/reloaded-ii': 'LICENSE.md',
    'reloaded-project/reloaded.hooks': 'LICENSE.md', 'microsoft/detours.wiki': '../detours/LICENSE.md', 'tsudakageyu/minhook': 'LICENSE.txt',
    'cursey/safetyhook': 'LICENSE', 'stevemk14ebr/polyhook_2_0': 'LICENSE', 'reclassnet/reclass.net': 'LICENSE', 'scanmem/scanmem': 'COPYING',
    'perfare/il2cppdumper': 'LICENSE', 'praydog/reframework': 'LICENSE', 'luadist/lua': 'COPYRIGHT', 'luajit/luajit': 'COPYRIGHT',
    'asweigart/pyautogui': 'LICENSE.txt', 'maaxyz/maaframework': 'LICENSE.md', 'ketho/vscode-wow-api': 'LICENSE',
    'wireshark/wireshark': 'COPYING', 'mamedev/mame': 'COPYING', 'libretro/docs': 'LICENSE',
    'golang/go': 'LICENSE', 'go-delve/delve': 'LICENSE', 'refirmlabs/binwalk': 'LICENSE', 'plougher/squashfs-tools': 'COPYING',
    'mandiant/goresym': 'LICENSE',
    'pwncollege/computing-101': 'LICENSE', 'vector35/binaryninja-api': 'LICENSE.txt', 'hugsy/gef': 'LICENSE',
    'mandiant/speakeasy': 'LICENSE.txt', 'onekey-sec/unblob': 'LICENSE', 'microsoft/windbg-samples': 'LICENSE',
    'emproof-com/workshop_firmware_reverse_engineering': 'LICENSE',
    'x64dbg/docs': 'LICENSE', 'virustotal/yara': 'COPYING', 'pwndbg/pwndbg': 'LICENSE.md',
    'apple-oss-distributions/xnu': 'APPLE_LICENSE', 'drduh/macos-security-and-privacy-guide': 'LICENSE',
    'python/cpython': 'LICENSE', 'rust-lang/book': 'LICENSE-MIT', 'rust-lang/reference': 'LICENSE-MIT',
    'golang/website': 'LICENSE', 'dart-lang/site-www': 'LICENSE', 'postgres/postgres': 'COPYRIGHT', 'git/git': 'COPYING',
    'angr/angr': 'LICENSE', 'frida/frida-website': 'COPYING', 'mbcproject/mbc-markdown': 'tou.md',
    'mitre-attack/attack-stix-data': 'LICENSE.txt', 'torvalds/linux': 'LICENSES/preferred/GPL-2.0',
    'nationalsecurityagency/ghidra': 'NOTICE',
}

OUT.mkdir(parents=True, exist_ok=True)
for name, (subject, sources) in PACKS.items():
    if sys.argv[3:] and name not in sys.argv[3:]: continue
    about, terms, pages, seen = [], [], [], {}
    for source, repo, holder, license, read in sources:
        if repo.startswith('guides/'):
            commit, address = 'written for this collection', f'{HOME}/tree/knowledge-packs/{repo}'
        elif (ROOT / repo / '.git').exists():
            commit = subprocess.run(['git', '-C', ROOT / repo, 'log', '-1', '--format=%h, %cs'], capture_output=True, text=True, check=True).stdout.strip()
            address = 'https://github.com/' + (repo[:-5] + '/wiki' if repo.endswith('.wiki') else repo)
        else:
            commit, address = 'downloaded ' + json.loads((ROOT / repo / 'pages.json').read_text())['fetched'], 'https://' + repo
        found = [p for p in read() if len(p.text.split()) >= 15]
        about.append(f'- {source}: copyright {holder}. {license}. From {address} ({commit}), {len(found)} pages.')
        years = sorted(p.changed[:4] for p in found if p.changed)
        if years: about[-1] += f' Half of them changed in {years[len(years) // 2]} or later.'
        if repo in TERMS:
            words = (ROOT / repo / TERMS[repo]).read_text().strip()
            same = seen.get(' '.join(words.split()))
            terms.append(f'### {source}\n\n' + (f'The same text as for {same} above.' if same else f'```text\n{words}\n```'))
            seen.setdefault(' '.join(words.split()), source)
        def title(p):
            old = p.changed and datetime.date.today().year - int(p.changed[:4]) > OLD
            return p.title + (f' (last changed {p.changed[:4]})' if old else '')
        def body(p):
            t = re.sub(chr(10) + "{3,}", chr(10) * 2, p.text).strip()
            if len(re.findall(r'(?m)^\s*```', t)) % 2: t += '\n```'
            return t
        pages += [f'# {source}: {title(p)}\n\n{body(p)}' for p in found]
        print(name, source, len(found), sum(len(p.text) for p in found))
    intro = (f'# About this pack: {subject}\n\nA collection of openly licensed references. Each page is under the license of its source. '
             'Headings were moved, and pictures and page settings were removed. No source endorses this collection.'
             + (f' Pages that did not change in the last {OLD} years have the year in their title: check those for newer versions.' if any('(last changed ' in p.split(chr(10))[0] for p in pages) else '') + '\n\n'
             + '\n'.join(about) + ('\n\n## License texts\n\n' + '\n\n'.join(terms) if terms else ''))
    # Malware samples and some examples hold live addresses and tokens of their owners.
    pages = [re.sub(r'(api/webhooks/\d+/|\bbot\d{8,}:)[\w-]{20,}|(hooks\.slack\.com/services/)[\w/]{20,}', r'\1\2(removed)', p) for p in pages]
    path = OUT / f'{name}.md'
    path.write_text('\n\n'.join([intro, *pages]) + '\n')
    print(path, path.stat().st_size)
