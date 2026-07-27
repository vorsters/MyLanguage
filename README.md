# MyLanguage
Linking an ANTLR generated lexer to my interpreter classes and the running programs created in the lexer's language.

Two implementations of the same language/grammar live side by side:

- [`mylanguage_csharp/`](mylanguage_csharp/) — the original C# runtime(s), built with
  ANTLR3 and ANTLR4 (`MyLanguage.sln`, open in Visual Studio).
- [`mylanguage_python/`](mylanguage_python/) — a Python/ANTLR4 port (see its
  [README](mylanguage_python/README.md) for setup, running samples, tests, and
  how the grammar connects to the runtime).
- [`mylanguage_vscode/`](mylanguage_vscode/) — a VSCode extension adding
  `.myl` syntax highlighting and live syntax-error diagnostics (a language
  server reusing `mylanguage_python`'s parser — see its
  [README](mylanguage_vscode/README.md)). Formatting is the one piece of
  "make a linter" not yet built.

The grammar (`MyLangV4Lexer.g4` / `MyLangV4Parser.g4`) exists as two synced copies,
one per implementation — `mylanguage_csharp/MyLanguageGrammar_ANTLR4/Grammar/` and
`mylanguage_python/grammar/`. Keep them in sync by hand when editing either.

TODO: For loops and Arrays