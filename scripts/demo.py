#!/usr/bin/env python3
"""Local, read-through demo viewer. The agents still produce the Markdown files."""
import argparse
import html
import json
import re
import shutil
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ('design.png', 'reference.png', 'reference-link.md', 'image-text.md', 'trademark-keywords.md')
PAGES = {
    'rules': ('Project rules', 'AGENTS.md'),
    'agents': ('Agent definitions', None),
    'inputs': ('Inputs', None),
    'title': ('Title handoff', 'drafts/title.md'),
    'keyword': ('Keyword handoff', 'drafts/keyword-check.md'),
    'sheet': ('Review sheet', 'outputs/check-sheet.md'),
}


def text_file(rel):
    p = ROOT / rel
    return p.read_text() if p.is_file() else None


def esc(s):
    return html.escape(s, quote=True)


def safe_image_path(raw):
    p = (ROOT / 'outputs' / raw).resolve()
    return p if p in ((ROOT / 'sources/reference.png').resolve(), (ROOT / 'sources/design.png').resolve()) and p.is_file() else None


def markdown(s):
    # Escape the input, then render only the few constructs our sheet uses.
    lines = []
    for raw in s.splitlines():
        line = esc(raw)
        line = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', line)
        if raw.startswith('|'):
            continue  # Image table is rendered from its validated paths separately.
        if raw.startswith('# '):
            lines.append('<h2>' + line[2:] + '</h2>')
        elif raw.startswith('- '):
            lines.append('<p class="risk">• ' + line[2:] + '</p>')
        elif raw.strip():
            lines.append('<p>' + line + '</p>')
    return '\n'.join(lines)


def sheet_body(s):
    paths = re.findall(r'!\[[^\]]*\]\(([^)]+)\)', s)
    pics = []
    for i, raw in enumerate(paths):
        p = safe_image_path(raw)
        if p:
            pics.append('<figure><img src="/image/' + p.name + '"><figcaption>' + ('Reference photo' if p.name == 'reference.png' else 'New design') + '</figcaption></figure>')
        else:
            pics.append('<p class="warning">Image unavailable: ' + esc(raw) + '</p>')
    if len(pics) != 2:
        pics.append('<p class="warning">The sheet must contain two valid image links.</p>')
    return '<div class="images">' + ''.join(pics) + '</div>' + markdown(s)


def page(which):
    title, rel = PAGES[which]
    nav = ''.join(f'<a class="{"active" if k == which else ""}" href="/?view={k}">{esc(v[0])}</a>' for k, v in PAGES.items())
    if which == 'agents':
        body = '<h2>.opencode</h2><p>agents / skills / commands</p>'
        for f in ['agents/coordinator.md', 'agents/title-writer.md', 'agents/keyword-checker.md', 'agents/sheet-builder.md', 'commands/run.md']:
            body += '<h3>' + esc('.opencode/' + f) + '</h3><pre>' + esc(text_file('.opencode/' + f) or 'Missing') + '</pre>'
    elif which == 'inputs':
        body = '<div class="images"><figure><img src="/image/reference.png"><figcaption>sources/reference.png</figcaption></figure><figure><img src="/image/design.png"><figcaption>sources/design.png</figcaption></figure></div>'
        for name in REQUIRED[2:]:
            body += '<h3>sources/' + name + '</h3><pre>' + esc(text_file('sources/' + name) or 'Missing') + '</pre>'
    else:
        s = text_file(rel)
        body = '<p class="file">' + esc(rel) + '</p>'
        if s is None:
            body += '<h2>Not generated yet</h2><p>Run /run in OpenCode, then refresh this page.</p>'
        else:
            body += sheet_body(s) if which == 'sheet' else '<pre>' + esc(s) + '</pre>'
        if which == 'sheet' and s is not None:
            body += '<form method="post" action="/decision"><h3>Designer decision</h3><p>Compare both images and review the incomplete checks before deciding. This is your decision.</p><select name="decision" required><option value="">Choose…</option><option value="approve">approve</option><option value="drop">drop</option></select><input type="text" name="reason" required maxlength="300" placeholder="Your reason"><button>Save to check-sheet.md</button></form>'
            body += '<h3>Quality standards to check aloud</h3><ol><li>PNG, transparency, 300 DPI, sRGB, 28 × 28 cm — automated spec checker NOT BUILT.</li><li>Title and image text — zero matches with the supplied list only.</li><li>Both images visible; decision made and saved by the designer.</li><li>Nothing sent to Operations. Automated approval gate NOT BUILT.</li></ol>'
    return f'''<!doctype html><meta charset="utf-8"><title>TEMU IP Check — {esc(title)}</title>
<style>body{{font:20px/1.5 system-ui;margin:0;background:#edf1f5;color:#152339}}header{{padding:18px 30px;background:#152339;color:white}}nav{{display:flex;gap:8px;flex-wrap:wrap;background:white;padding:16px 30px;position:sticky;top:0}}nav a,button{{padding:8px 13px;border-radius:6px;text-decoration:none;color:#152339;background:#e7edf4;border:0;font:inherit}}nav a.active,button{{background:#cf5333;color:white}}main{{max-width:1200px;margin:26px auto;padding:24px 36px;background:white;border-radius:12px}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:18px/1.5 ui-monospace,monospace}}h2{{margin-top:10px}}.file,figcaption{{color:#526278}}.images{{display:flex;gap:24px}}figure{{flex:1;margin:0;text-align:center}}img{{max-width:100%;max-height:360px;object-fit:contain}}.warning,.risk{{background:#fff0e8;padding:12px}}input,select{{font:inherit;padding:8px;margin:4px}}input{{width:55%}}form{{border-top:1px solid #ccd4df;margin-top:24px;padding-top:12px}}</style>
<header>TEMU Listing IP Check · local file viewer</header><nav>{nav}<a href="/?view={which}">Refresh files</a></nav><main><h1>{esc(title)}</h1>{body}</main>'''


def save_decision(decision, reason):
    if decision not in ('approve', 'drop') or not reason.strip() or len(reason) > 300:
        raise ValueError('Choose approve/drop and enter a short reason.')
    p = ROOT / 'outputs/check-sheet.md'
    s = p.read_text()
    pattern = r'(?:\*\*)?Designer decision \(approve or drop\):(?:\*\*)?[^\n]*'
    if len(re.findall(pattern, s)) != 1:
        raise ValueError('Exactly one decision field is required; inspect the sheet.')
    # Put the decision in its own paragraph even if an editor joined it to a risk.
    replacement = '\n\n**Designer decision (approve or drop):** ' + decision
    s = re.sub(pattern, lambda _: replacement, s)
    s = re.sub(r'\n\n\*\*Designer reason:\*\*[^\n]*', '', s)
    reason = reason.replace('\r', ' ').replace('\n', ' ')
    p.write_text(s.rstrip() + '\n\n**Designer reason:** ' + reason + '\n')


class Handler(BaseHTTPRequestHandler):
    def send(self, code, body, mime='text/html; charset=utf-8'):
        self.send_response(code); self.send_header('Content-Type', mime)
        self.send_header('Cache-Control', 'no-store'); self.end_headers()
        self.wfile.write(body if isinstance(body, bytes) else body.encode())

    def do_GET(self):
        u = urlparse(self.path)
        if u.path in ('/image/reference.png', '/image/design.png'):
            p = ROOT / 'sources' / u.path.rsplit('/', 1)[1]
            return self.send(200, p.read_bytes(), 'image/png') if p.is_file() else self.send(404, 'Missing image')
        if u.path != '/':
            return self.send(404, 'Not found')
        which = parse_qs(u.query).get('view', ['rules'])[0]
        return self.send(200, page(which)) if which in PAGES else self.send(404, 'Unknown view')

    def do_POST(self):
        # Only an explicit same-origin local form may record a human decision.
        if self.path != '/decision' or self.headers.get('Origin') != 'http://' + self.headers.get('Host', ''):
            return self.send(403, 'Same-origin form required')
        try:
            n = int(self.headers.get('Content-Length', '0'))
            if not 0 < n < 2048:
                raise ValueError('Invalid form length')
            d = parse_qs(self.rfile.read(n).decode())
            save_decision(d.get('decision', [''])[0], d.get('reason', [''])[0])
        except (ValueError, OSError) as e:
            return self.send(400, esc(str(e)))
        self.send_response(303); self.send_header('Location', '/?view=sheet'); self.end_headers()

    def log_message(self, *_):
        pass


def prepare(case):
    source = ROOT / 'test-data' / case
    if not source.is_dir():
        raise ValueError('Unknown test case')
    archive = ROOT / '.demo-archive' / datetime.now().strftime('%Y%m%d-%H%M%S-%f')
    for directory in ('sources', 'drafts', 'outputs'):
        target = ROOT / directory
        (archive / directory).mkdir(parents=True)
        for p in target.iterdir():
            if p.is_file() and p.name != '.gitkeep':
                shutil.move(str(p), archive / directory / p.name)
    for p in source.iterdir():
        if p.name in REQUIRED:
            shutil.copy2(p, ROOT / 'sources' / p.name)
    print(f'Prepared {case}; previous files archived. No generated reports remain.')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest='action', required=True)
    prep = sub.add_parser('prepare'); prep.add_argument('case', choices=('normal', 'keyword-in-image', 'missing-image-text', 'missing-reference'))
    server = sub.add_parser('serve'); server.add_argument('--port', type=int, default=19495)
    args = ap.parse_args()
    if args.action == 'prepare':
        prepare(args.case)
    else:
        print(f'Local viewer: http://127.0.0.1:{args.port}/', flush=True)
        HTTPServer(('127.0.0.1', args.port), Handler).serve_forever()
