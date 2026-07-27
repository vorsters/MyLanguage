"""
MyLanguage LSP server -- live syntax-error diagnostics for .myl files.

Reuses the exact same generated ANTLR lexer/parser as the interpreter
(runtime/diagnostics.py), so "what the language server flags as an error" and
"what main.py refuses to run" can never drift apart -- there's only one
grammar-checking codepath.

Started by the VSCode client extension (mylanguage_vscode) over stdio:
    python -m lsp.server
"""
from __future__ import annotations
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
for _p in (_ROOT, os.path.join(_ROOT, "generated")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from lsprotocol import types
from pygls.lsp.server import LanguageServer

from runtime.diagnostics import check_source

server = LanguageServer("mylanguage-lsp", "v0.1.0")


def _publish_diagnostics(ls: LanguageServer, uri: str, text: str) -> None:
    diagnostics = [
        types.Diagnostic(
            range=types.Range(
                start=types.Position(line=issue.line - 1, character=issue.column),
                end=types.Position(
                    line=issue.line - 1, character=issue.column + issue.length
                ),
            ),
            message=issue.message,
            severity=types.DiagnosticSeverity.Error,
            source="mylanguage",
        )
        for issue in check_source(text)
    ]
    ls.text_document_publish_diagnostics(
        types.PublishDiagnosticsParams(uri=uri, diagnostics=diagnostics)
    )


@server.feature(types.TEXT_DOCUMENT_DID_OPEN)
def did_open(ls: LanguageServer, params: types.DidOpenTextDocumentParams):
    _publish_diagnostics(ls, params.text_document.uri, params.text_document.text)


@server.feature(types.TEXT_DOCUMENT_DID_CHANGE)
def did_change(ls: LanguageServer, params: types.DidChangeTextDocumentParams):
    doc = ls.workspace.get_text_document(params.text_document.uri)
    _publish_diagnostics(ls, params.text_document.uri, doc.source)


@server.feature(types.TEXT_DOCUMENT_DID_SAVE)
def did_save(ls: LanguageServer, params: types.DidSaveTextDocumentParams):
    doc = ls.workspace.get_text_document(params.text_document.uri)
    _publish_diagnostics(ls, params.text_document.uri, doc.source)


def main():
    server.start_io()


if __name__ == "__main__":
    main()
