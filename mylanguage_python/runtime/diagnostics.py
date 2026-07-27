"""
Parse-only syntax checking, used by the LSP server (lsp/server.py) to produce
diagnostics. Deliberately does not build/evaluate the AST -- just lexing +
parsing, so it's safe to run on every keystroke (no side effects, no risk of
an infinite `while` loop in the program under edit actually executing).
"""
from __future__ import annotations
import os
import sys
from typing import List, NamedTuple

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
for _p in (_ROOT, os.path.join(_ROOT, "generated")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from generated.MyLangV4Lexer import MyLangV4Lexer
from generated.MyLangV4Parser import MyLangV4Parser


class SyntaxIssue(NamedTuple):
    line: int       # 1-based, as ANTLR reports it
    column: int     # 0-based
    length: int     # width of the offending token, at least 1
    message: str


class _CollectingErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.issues: List[SyntaxIssue] = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        length = 1
        if offendingSymbol is not None and getattr(offendingSymbol, "text", None):
            length = max(1, len(offendingSymbol.text))
        self.issues.append(SyntaxIssue(line, column, length, msg))


def check_source(source: str) -> List[SyntaxIssue]:
    """Lex + parse `source` and return every syntax issue found (empty list
    if the source parses cleanly). Never raises on malformed input -- ANTLR's
    error-recovery keeps parsing and reports issues instead of throwing.
    """
    listener = _CollectingErrorListener()

    lexer = MyLangV4Lexer(InputStream(source))
    lexer.removeErrorListeners()
    lexer.addErrorListener(listener)

    parser = MyLangV4Parser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(listener)

    parser.program()
    return listener.issues
