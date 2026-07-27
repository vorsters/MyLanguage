# MyLanguage VSCode extension

Two pieces of tooling for `.myl` files:

1. **Syntax highlighting** — a plain **TextMate grammar** (`syntaxes/myl.tmLanguage.json`).
   Regex-based token coloring only, no parsing, no knowledge of whether the
   code is actually valid.
2. **Live syntax-error diagnostics** — a thin TypeScript client
   (`src/extension.ts`, using `vscode-languageclient`) that spawns
   `mylanguage_python/lsp/server.py` as a subprocess and speaks the Language
   Server Protocol to it over stdio. The server reuses the exact same
   generated ANTLR lexer/parser as the interpreter
   (`runtime/diagnostics.py`) — whatever `main.py` would refuse to run,
   VSCode now underlines in red as you type.

(Formatting is the remaining, not-yet-built piece — see the repo root README.)

## Setup (one-time)

```powershell
cd mylanguage_vscode
npm install
```

The Python side needs `pygls` in the same `.venv` the rest of the repo uses:

```powershell
.venv\Scripts\pip install -r mylanguage_python\requirements-lsp.txt
```

## Try it (no permanent install needed)

Open the repo root in VSCode and run the **"MyLanguage: Try syntax
highlighting + diagnostics (Extension Dev Host)"** launch config (F5, or the
Run and Debug panel). This compiles the TypeScript client
(`preLaunchTask` runs `npm run compile` first) and opens a second VSCode
window with the extension loaded, at the repo root (has to be the repo root,
not a subfolder — the client locates `.venv`/`lsp/server.py` by searching the
open workspace folder(s) for `mylanguage_python/lsp/server.py`).

- Open any sample under `mylanguage_python/samples/` to see highlighting.
- Introduce a deliberate typo (e.g. delete a `;`, or a stray `{`) and you
  should see a red squiggle appear within a keystroke or two, with the exact
  same message ANTLR would print on the command line. Fix it and the
  squiggle disappears.

While iterating: edit `syntaxes/myl.tmLanguage.json` or
`language-configuration.json` and just reload the Dev Host window
(`Ctrl+Shift+P` -> "Developer: Reload Window"). Edit `src/extension.ts` or
`lsp/server.py` and you'll additionally need to stop and re-run the launch
config (`src/`, because it's compiled; `server.py`, because the Dev Host
spawned a subprocess of it that needs restarting).

## Configuration

The client assumes the repo's standard layout: `.venv\Scripts\python.exe` at
the workspace root, and `mylanguage_python\lsp\server.py`. If either moves,
override via settings:

- `mylanguage.pythonPath`
- `mylanguage.serverScript`

## What highlighting covers

- Keywords: `declare`, `program`, `function`, `if`, `then`, `else`, `while`,
  `call`, `run`, `return`, `print`, `end`, `AND`, `OR`
- Function/program names highlighted distinctly right after
  `declare function:`, `declare program:`, `call`, and `run program`
- Strings (`"..."`), line comments (`//`), block comments (`/* */`)
- Numbers (int and float)
- All operators (`:=`, `++`, `--`, `+=`, `-=`, `==`, `<=`, `=>` — note `=>`,
  not `>=`, is what the grammar actually lexes as "greater-or-equal", a
  pre-existing quirk carried over from `MyLangV4Lexer.g4`), `` ` `` (abs),
  `^` (exponent / uppercase), `!` (print emphasis)

## What diagnostics cover (and don't)

The language server only lexes + parses (`runtime/diagnostics.py`) — it
never builds the AST or evaluates the program, so it's safe to run on every
keystroke: no risk of an in-progress `while` loop in the file you're editing
actually executing, and no `print` side effects. That also means it only
catches **syntax** errors (things ANTLR's parser rejects), not semantic ones
like calling an undefined function or variable — those are still only caught
at actual runtime by `main.py`.

## Installing permanently (not just Dev Host)

```powershell
npm install -g @vscode/vsce
cd mylanguage_vscode
vsce package
code --install-extension mylanguage-support-0.2.0.vsix
```

`vsce package` runs `npm run compile` automatically first (via the
`vscode:prepublish` script), so the `.vsix` always contains fresh compiled
JS. After installing, reload the window (`Ctrl+Shift+P` -> "Developer:
Reload Window") to pick it up in windows that were already open.

Re-run `vsce package` + `--install-extension` after any change to
`src/extension.ts`, `lsp/server.py`, or the grammar (or bump `version` in
`package.json` first — VSCode otherwise thinks you're installing the same
version again).

If `code --install-extension ...` fails with `bad option:
--install-extension`, `code` resolved to `Code.exe` itself rather than the
CLI wrapper script. Call the wrapper explicitly instead:
`"C:\Program Files\Microsoft VS Code\bin\code.cmd" --install-extension ...`

`vsce package` produces a `.vsix` file — this is a **build artifact**, not
source (same category as `bin/`/`obj/` for the C# projects, `out/` and
`node_modules/` here, or `__pycache__/` for Python): a zip of the compiled
extension with a manifest, nothing more. It doesn't need to live in this
folder or in git — move/rename/copy it anywhere, it installs the same way
from any path, and it's fully regenerable at any time as long as `vsce` is
installed (`npm install -g @vscode/vsce`, one-time, global — not
per-project). Don't commit the `.vsix` itself.
