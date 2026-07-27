"""
Interpreter – ties together the ANTLR4 lexer/parser, visitor, and execution context.
"""
from __future__ import annotations
import sys
import os

# Ensure 'generated' is importable regardless of working directory
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(_HERE)
for _p in (_ROOT, os.path.join(_ROOT, "generated")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from antlr4 import CommonTokenStream, FileStream, InputStream
from generated.MyLangV4Lexer import MyLangV4Lexer
from generated.MyLangV4Parser import MyLangV4Parser
from .visitor import RuntimeVisitor
from .context import MyContext
from .nodes import MyProgramDeclNode


def _build_tree(source: str, is_file: bool = True):
    if is_file:
        stream = FileStream(source, encoding="utf-8")
    else:
        stream = InputStream(source)
    lexer = MyLangV4Lexer(stream)
    token_stream = CommonTokenStream(lexer)
    parser = MyLangV4Parser(token_stream)
    return parser.program()


def run_file(path: str, debug: bool = False) -> MyContext:
    """Parse and execute a .myl file; returns the execution context."""
    tree = _build_tree(path, is_file=True)
    visitor = RuntimeVisitor(debug=debug)
    program_node: MyProgramDeclNode = visitor.visitProgram(tree)

    global_ctx = MyContext()
    program_node.evaluate(global_ctx)          # registers program
    result_ctx = program_node.run(global_ctx)  # executes it
    return result_ctx


def run_source(source: str, debug: bool = False) -> MyContext:
    """Parse and execute a MyLanguage source string; returns the execution context."""
    tree = _build_tree(source, is_file=False)
    visitor = RuntimeVisitor(debug=debug)
    program_node: MyProgramDeclNode = visitor.visitProgram(tree)

    global_ctx = MyContext()
    program_node.evaluate(global_ctx)
    result_ctx = program_node.run(global_ctx)
    return result_ctx
