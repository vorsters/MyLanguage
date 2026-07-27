# MyLanguage VSCode extension

Syntax highlighting for `.myl` files. This is a plain **TextMate grammar**
extension — regex-based token coloring only, no parsing, no knowledge of
whether the code is actually valid. (Live error diagnostics and formatting
are separate, bigger pieces of tooling — see the repo root README.)

## Try it (no install needed)

Open the repo root in VSCode and run the **"MyLanguage: Try syntax
highlighting (Extension Dev Host)"** launch config (F5, or the Run and Debug
panel). This opens a second VSCode window with this extension loaded and
`mylanguage_python/samples/` open — click any `.myl` file to see highlighting.

Edit `syntaxes/myl.tmLanguage.json` (or `language-configuration.json`) in the
*original* window, then reload the Dev Host window
(`Ctrl+Shift+P` -> "Developer: Reload Window") to see the change.

## What's covered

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

## Installing it permanently (not just Dev Host)

```powershell
npm install -g @vscode/vsce
cd mylanguage_vscode
vsce package
code --install-extension mylanguage-support-0.1.0.vsix
```

After that, `.myl` files get highlighting in your normal VSCode windows, no
Dev Host required. Re-run `vsce package` + `--install-extension` after any
grammar change (or bump the `version` in `package.json` first — VSCode
otherwise thinks you're installing the same version again). After installing,
reload the window (`Ctrl+Shift+P` -> "Developer: Reload Window") to pick it up
in windows that were already open.

If `code --install-extension ...` fails with `bad option: --install-extension`,
`code` resolved to `Code.exe` itself rather than the CLI wrapper script. Call
the wrapper explicitly instead:
`"C:\Program Files\Microsoft VS Code\bin\code.cmd" --install-extension ...`

`vsce package` produces a `.vsix` file — this is a **build artifact**, not
source (same category as `bin/`/`obj/` for the C# projects, or `__pycache__/`
for Python): it's a zip of `package.json` + `language-configuration.json` +
`syntaxes/` with a manifest, nothing more. It doesn't need to live in this
folder or in git — move/rename/copy it anywhere, it installs the same way
from any path. It's also fully regenerable at any time from the files already
in this repo, as long as `vsce` is installed (`npm install -g @vscode/vsce`,
one-time, global — not per-project). Don't commit the `.vsix` itself.
