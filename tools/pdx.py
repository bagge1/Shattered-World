"""Minimal Paradox (Jomini) script parser.

parse(text) -> list of (key, op, value) where value is a str or a nested list.
Bare values inside a block (e.g. location lists) appear as (value, None, None).
"""
import re

_TOKEN = re.compile(r'#[^\n]*|"(?:[^"\\]|\\.)*"|[{}]|[<>!=]=|[=<>]|[^\s{}=<>#"]+')


def tokenize(text):
    for m in _TOKEN.finditer(text):
        t = m.group(0)
        if not t.startswith('#'):
            yield t


def parse(text):
    if text.startswith('﻿'):
        text = text[1:]
    toks = list(tokenize(text))
    pos = 0

    def block():
        nonlocal pos
        out = []
        while pos < len(toks):
            t = toks[pos]
            if t == '}':
                pos += 1
                return out
            if t == '{':
                pos += 1
                out.append((None, None, block()))
                continue
            pos += 1
            if pos < len(toks) and toks[pos] in ('=', '<', '>', '<=', '>=', '!=', '=='):
                op = toks[pos]
                pos += 1
                v = toks[pos]
                pos += 1
                if v == '{':
                    v = block()
                elif pos < len(toks) and toks[pos] == '{' and re.match(r'^(hsv|rgb|hsv360)$', v):
                    pos += 1
                    v = (v, block())
                out.append((t, op, v))
            else:
                out.append((t, None, None))
        return out

    return block()


def read(path):
    with open(path, encoding='utf-8-sig') as f:
        return parse(f.read())


def get(block, key, default=None):
    for k, _, v in block:
        if k == key:
            return v
    return default


def get_all(block, key):
    return [v for k, _, v in block if k == key]


def values(block):
    """Bare values in a block (e.g. a location list)."""
    return [k for k, op, _ in block if op is None and k is not None]


def strip_quotes(s):
    return s[1:-1] if s and s.startswith('"') and s.endswith('"') else s


def _fmt_value(v, indent):
    if isinstance(v, tuple):  # colour: (kind, block)
        return v[0] + ' { ' + ' '.join(k for k, _, _ in v[1]) + ' }'
    if isinstance(v, list):
        return dump(v, indent + 1, braces=True)
    return v


def dump(block, indent=0, braces=False):
    """Serialise a parsed block back to Paradox script."""
    pad = '\t' * indent
    # short blocks of bare values go on one line
    if braces and block and all(op is None and k is not None for k, op, _ in block):
        words = [k for k, _, _ in block]
        if sum(len(w) + 1 for w in words) < 100:
            return '{ ' + ' '.join(words) + ' }'
    lines = []
    for k, op, v in block:
        if k is None:
            lines.append(pad + dump(v, indent, braces=True))
        elif op is None:
            lines.append(pad + k)
        else:
            lines.append(f'{pad}{k} {op} {_fmt_value(v, indent)}')
    body = '\n'.join(lines)
    if braces:
        outer = '\t' * (indent - 1) if indent else ''
        return '{\n' + body + '\n' + outer + '}'
    return body + '\n'
