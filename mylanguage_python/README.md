# MyLanguage — Python Runtime

A Python/ANTLR4 port of the original C# MyLanguage interpreter (see the repo root
for the original ANTLR3/ANTLR4 grammars and the C# runtime this was ported from).

## Setup

```powershell
# from the repo root
python -m venv .venv
.venv\Scripts\pip install -r mylanguage_python\requirements-dev.txt
```

VSCode will auto-select `.venv` (see `.vscode/settings.json`). Recommended extensions
are listed in `.vscode/extensions.json` — VSCode will prompt to install them.

## Running a program

```powershell
.venv\Scripts\python mylanguage_python\main.py mylanguage_python\samples\hello.myl
.venv\Scripts\python mylanguage_python\main.py --source "declare program: hello { { print \"hi\"; } }"
```

Add `--debug` to see the visitor's parse trace.

Or use the "MyLanguage: Run current .myl file" launch config in VSCode (F5 with a
`.myl` file open).

## Tests

```powershell
.venv\Scripts\python -m pytest mylanguage_python\tests -v
```

`tests/test_samples.py` runs every sample in `samples/` and pins down its expected
stdout / final variables, so grammar or runtime changes that break a sample are
caught immediately. `tests/test_diagnostics.py` covers `runtime/diagnostics.py`
(the parse-only syntax checker behind the VSCode language server, see below).

## Regenerating the parser from the grammar

If you edit `grammar/MyLangV4Lexer.g4` or `grammar/MyLangV4Parser.g4`, regenerate
the Python lexer/parser/visitor:

```powershell
.venv\Scripts\antlr4 -Dlanguage=Python3 -visitor -o generated grammar\MyLangV4Lexer.g4 grammar\MyLangV4Parser.g4
```

(`antlr4-tools`, installed via `requirements-dev.txt`, manages the Java jar and JDK
for you — no manual Java install needed.) `generate.bat` / `generate.sh` do the same
thing using a manually-downloaded jar, kept for parity with how the C# project's
grammar was originally regenerated.

## Project layout

```
grammar/      MyLangV4Lexer.g4 / MyLangV4Parser.g4 — the ANTLR4 grammar (kept in
              sync with MyLanguageGrammar_ANTLR4/Grammar/ at the repo root)
generated/    ANTLR4-generated lexer/parser/visitor (regenerate, don't hand-edit)
runtime/      Hand-written interpreter: AST nodes (nodes.py), the tree->AST visitor
              (visitor.py), execution context (context.py), the run_file/
              run_source entry points (interpreter.py), and the parse-only
              syntax checker used by the language server (diagnostics.py)
lsp/          The MyLanguage language server (server.py) — see "Language
              server" below. Only needed if you're working on VSCode tooling,
              not for running .myl programs.
samples/      .myl sample programs (mirrors "TestMyLanguageApp/Sample Programs")
tests/        pytest suite over samples/ and diagnostics.py
main.py       CLI entry point
```

## Architecture: how the grammar connects to the Python code

Nothing in `grammar/*.g4` runs at interpret-time — ANTLR is a **code generator**.
You run it once (see "Regenerating the parser" above) and it writes plain Python
into `generated/`. From then on, running a `.myl` program never touches ANTLR
itself; it only imports that generated code. The pipeline for every run
(`runtime/interpreter.py`) is:

```
source text (.myl)
     │  MyLangV4Lexer            (generated/MyLangV4Lexer.py)
     ▼
token stream                     ('declare', 'program', ':', IDENTIFIER, '{', ...)
     │  MyLangV4Parser.program() (generated/MyLangV4Parser.py)
     ▼
ANTLR parse tree                 (ProgramContext -> FuncdeclContext -> ... -> ExpressionContext)
     │  RuntimeVisitor            (runtime/visitor.py — hand-written)
     ▼
MyLanguage AST                   (MyProgramDeclNode, MyIfStatement, MyAddNode, ... — runtime/nodes.py)
     │  node.evaluate(context)   (runtime/nodes.py + runtime/context.py — hand-written)
     ▼
program output / final variables
```

Everything left of `RuntimeVisitor` is generated and mechanical; everything from
`RuntimeVisitor` onward is hand-written and is where all of MyLanguage's actual
behavior lives. This split matters in practice: if you want to *change syntax*
(what's legal to write), you edit a `.g4` file and regenerate. If you want to
*change behavior* (what a legal program does), you almost never touch the
grammar — you edit `nodes.py` and/or `visitor.py`.

For every rule (or labeled alternative) in `MyLangV4Parser.g4`, ANTLR generates:

- a **context class** in `generated/MyLangV4Parser.py` that represents that
  piece of parse tree and knows how to access its children, and
- an empty **stub method** of the same name (`visitXxx`) in
  `generated/MyLangV4ParserVisitor.py`, which `RuntimeVisitor` (in `visitor.py`)
  subclasses and overrides.

The shape of the grammar rule decides what the generated context class looks
like, which in turn decides what your `visitXxx` override can read off `ctx`.
A few concrete cases:

**1. Lexer tokens need no visitor method at all.** `PLUS : '+';` and
`INT : DIGIT+;` in `MyLangV4Lexer.g4` just produce token types. They show up as
terminal nodes inside whatever parser rule uses them, fetched via accessors
like `ctx.PLUS()` or `ctx.getText()` — there's no `visitPlusToken` to write.

**2. A plain (unlabeled) parser rule → one context class, one visit method.**
```
blockstatement : LCURLY statement* RCURLY ;
```
generates `BlockstatementContext` with a `.statement()` accessor (returns the
list of child `StatementContext`s). `visitor.py`'s `visitBlockstatement`
loops over `ctx.statement()`, recursively visits each, and collects the results
into a `MyStatementListNode` — the AST node whose `evaluate()` later runs each
statement in order.

**3. Labeled alternatives → one context class + one visit method *per label*.**
`expression` has ~20 alternatives, each tagged with a `#label`:
```
expression
    : ... 
    | left=expression PLUS right=expression #plus
    | INT                                    #int
    ...
```
This generates a separate `PlusContext` and `IntContext` (among many others),
each with its own accessors — `PlusContext` exposes `.left` / `.right`
(sub-expressions), `IntContext` exposes `.getText()` (the raw digits). ANTLR
dispatches to the right `visitXxx` automatically based on which alternative
actually matched, so `visitor.py` just implements one small method per shape:
`visitPlus` builds a `MyAddNode(left, right)`, `visitInt` builds a
`MyValueNode(int(ctx.getText()))`. Same idea for the increment/decrement
operators — e.g. `varMinusEquals: IDENTIFIER MINUS_EQUALS incval=expression`
generates `VarMinusEqualsContext` with `.IDENTIFIER()` and the named label
`.incval`, and `visitVarMinusEquals` reads exactly those two pieces to build a
`MyVarIncrementNode`.

**4. `+=` labels collect a list.** `funcdecl`'s parameter list —
```
funcdecl : DECLARE FUNCTION COLON funcname=IDENTIFIER LPAREN
           (params+=IDENTIFIER (COMMA params+=IDENTIFIER)*)? RPAREN blockstatement ;
```
— makes ANTLR expose `ctx.params` as a plain Python **list** of matched
tokens (one per identifier in the parameter list), instead of a single value.
`visitFuncdecl` turns that into `[p.text for p in ctx.params]`. `funccall`'s
`args+=expression` works the same way, giving `ctx.args` as a list of
sub-expression contexts.

Once `RuntimeVisitor` has walked the whole tree, the result is a tree of plain
Python objects (`nodes.py`) that know nothing about ANTLR at all — a
`MyIfStatement` just holds three other AST nodes and calls `.evaluate()` on
them. That decoupling is why `runtime/` has no `generated`/antlr imports in
`nodes.py`, and why the grammar could gain a `funcdecl` alternative under
`statement` (see "Known language notes" below) without touching a single AST
node class — only `visitor.py`'s `visitStatement` needed one new branch.

## Language server

`lsp/server.py` is a [`pygls`](https://pypi.org/project/pygls/)-based Language
Server Protocol server that gives VSCode live red-squiggle syntax errors as
you edit a `.myl` file — see `mylanguage_vscode/` for the VSCode client that
talks to it. Install its one extra dependency (on top of the base runtime):

```powershell
.venv\Scripts\pip install -r mylanguage_python\requirements-lsp.txt
```

It's a thin wrapper: on `textDocument/didOpen` / `didChange` / `didSave`, it
runs the document's text through `runtime/diagnostics.py`'s `check_source()`
(lex + parse only, via a custom ANTLR `ErrorListener` that collects issues
instead of printing them) and publishes the result as LSP `Diagnostic`s.
Because it reuses the exact same generated parser the interpreter uses,
"what VSCode flags red" and "what `main.py` refuses to run" can never drift
apart — there's only one syntax-checking codepath in the whole project.

It only catches syntax errors, not semantic ones (undefined variables/
functions are still only caught at actual runtime) — and deliberately never
builds the AST or evaluates anything, so it's safe to run on every keystroke.

You can run it standalone (it talks LSP over stdio, so this mostly matters
for spotting import errors early): `.venv\Scripts\python -m lsp.server` then
Ctrl+C to stop — a real client is needed to see it do anything useful.

## Known language notes

- `declare function:` blocks may now appear anywhere a statement can (top-level
  under a program, or nested inside `{ }` blocks, `if`, `while`) — a function
  becomes callable as soon as its declaration statement executes. This matches
  `prog3_myl.myl` .. `prog5_myl.myl`, which nest function declarations inside
  blocks.
- Functions share one global function table per program run — there's no
  per-scope shadowing.
