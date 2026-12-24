#!/usr/bin/env python3
"""Builds knowledge packs: one Markdown file for each subject.

SOURCES holds a git clone of every source, at owner/name in lower case.
Every page keeps the name of its source, and each pack starts with the
licenses. The text is only changed to fit in one file: headings move down a
level, and pictures, page settings and comments are left out.

Usage: build_packs.py SOURCES OUTPUT [PACK...]
"""
import collections, html.parser, itertools, json, pathlib, re, subprocess, sys

import yaml

ROOT, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
Page = collections.namedtuple('Page', 'title text')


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
        yield Page(title[1] if title else path.stem, f'Rule: https://github.com/mandiant/capa-rules/blob/master/{path.relative_to(base)}\n```yaml\n{text}\n```')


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


def files(repo, *globs, convert=None, skip=r'(?i)(^|/)(readme|contributing|summary|license|changelog|toc|index|cover|metadata|code_of_conduct|security|releases|style_guide)\.'):
    base = ROOT / repo
    for path in sorted({p for g in globs for p in base.glob(g)}):
        name = str(path.relative_to(base))
        if not path.is_file() or re.search(skip, name): continue
        text = path.read_text(errors='replace')
        read = convert or {'.md': markdown, '.rst': rst, '.adoc': rst, '.html': web, '.sgml': docbook}[path.suffix]
        yield read(text, path.stem.replace('-', ' ').replace('_', ' '))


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
        (*MASTG, lambda: files('owasp/mastg', 'Document/0x04*.md', 'Document/0x05*.md', 'Document/0x06*.md', 'techniques/**/*.md', 'knowledge/**/*.md', 'tools/**/*.md', 'best-practices/*.md')),
        ('radare2 book', 'radareorg/radare2-book', 'The radare2 book authors', BY_SA, lambda: files('radareorg/radare2-book', 'src/**/*.md')),
        ('Ghidra', 'nationalsecurityagency/ghidra', 'National Security Agency', APACHE, lambda: itertools.chain(pdf('nationalsecurityagency/ghidra', 'GhidraDocs/GhidraClass/Advanced/improvingDisassemblyAndDecompilation.pdf', 'Improving disassembly and decompilation'), files('nationalsecurityagency/ghidra', 'GhidraDocs/languages/**/*.md', 'GhidraDocs/GhidraClass/Debugger/*.md', 'GhidraDocs/GhidraClass/**/*withNotes.html', 'GhidraDocs/GhidraClass/Intermediate/*.html', 'GhidraDocs/GhidraClass/Advanced/*.html', 'GhidraDocs/GhidraClass/AdvancedDevelopment/*.html', 'GhidraDocs/GhidraClass/BSim/*.md', 'GhidraDocs/CheatSheet.html'))),
        ('WinDbg', 'microsoftdocs/windows-driver-docs', 'Microsoft', BY, lambda: files('microsoftdocs/windows-driver-docs', 'windows-driver-docs-pr/debugger/**/*.md')),
        ('angr', 'angr/angr', 'The Regents of the University of California and others', 'BSD 2-Clause, text below', lambda: files('angr/angr', 'docs/**/*.md', 'docs/**/*.rst')),
        ('Frida', 'frida/frida-website', 'Ole André Vadla Ravnås and others', 'MIT, text below', lambda: files('frida/frida-website', '_i18n/en/_docs/**/*.md')),
        ('OWASP FSTM (firmware)', 'scriptingxss/owasp-fstm', 'Aaron Guzman and the OWASP Foundation', BY_SA, lambda: files('scriptingxss/owasp-fstm', '*.md', skip=r'(?i)contributing|license|summary')),
        ('x64dbg', 'x64dbg/docs', 'x64dbg', 'MIT, text below', lambda: files('x64dbg/docs', 'commands/**/*.md', 'commands/**/*.rst', 'introduction/*', 'gui/**/*.md', 'gui/**/*.rst', 'developers/**/*.md', 'developers/**/*.rst')),
        ('Rizin book', 'rizinorg/book', 'The Rizin book authors', BY, lambda: files('rizinorg/book', 'src/**/*.md')),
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
        ('XNU kernel', 'apple-oss-distributions/xnu', 'Apple Inc.', 'Apple Public Source License 2.0, text below', lambda: files('apple-oss-distributions/xnu', 'doc/**/*.md')),
        ('macOS Security Compliance Project', 'usnistgov/macos_security', 'NIST and contributors', BY, macos_rules),
        ('Santa', 'northpolesec/santa', 'North Pole Security and Google', APACHE, lambda: files('northpolesec/santa', 'docs/docs/**/*.md')),
        ('macOS Security and Privacy Guide', 'drduh/macos-security-and-privacy-guide', 'drduh', 'MIT, text below', lambda: files('drduh/macos-security-and-privacy-guide', 'README.md', skip='$^')),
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
    about, terms, pages = [], [], []
    for source, repo, holder, license, read in sources:
        commit = subprocess.run(['git', '-C', ROOT / repo, 'log', '-1', '--format=%h, %cs'], capture_output=True, text=True, check=True).stdout.strip()
        found = [p for p in read() if len(p.text.split()) >= 15]
        about.append(f'- {source}: copyright {holder}. {license}. From https://github.com/{repo} ({commit}), {len(found)} pages.')
        if repo in TERMS: terms.append(f'### {source}\n\n```text\n{(ROOT / repo / TERMS[repo]).read_text().strip()}\n```')
        pages += [f'# {source}: {p.title}\n\n{re.sub(chr(10) + "{3,}", chr(10) * 2, p.text).strip()}' for p in found]
        print(name, source, len(found), sum(len(p.text) for p in found))
    intro = (f'# About this pack: {subject}\n\nA collection of openly licensed references. Each page is under the license of its source. '
             'Headings were moved, and pictures and page settings were removed. No source endorses this collection.\n\n'
             + '\n'.join(about) + ('\n\n## License texts\n\n' + '\n\n'.join(terms) if terms else ''))
    path = OUT / f'{name}.md'
    path.write_text('\n\n'.join([intro, *pages]) + '\n')
    print(path, path.stat().st_size)
