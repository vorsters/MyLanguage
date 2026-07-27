#!/usr/bin/env bash
# generate.sh  –  Regenerate Python ANTLR4 parser/lexer from grammar (Linux/macOS)

ANTLR_JAR="antlr-4.13.2-complete.jar"
GRAMMAR_DIR="grammar"
OUT_DIR="generated"

if [ ! -f "$ANTLR_JAR" ]; then
  echo "Downloading ANTLR4 tool jar..."
  curl -L -o "$ANTLR_JAR" https://www.antlr.org/download/antlr-4.13.2-complete.jar
fi

echo "Generating Python3 parser from grammar files..."
java -jar "$ANTLR_JAR" -Dlanguage=Python3 -visitor -o "$OUT_DIR" \
  "$GRAMMAR_DIR/MyLangV4Lexer.g4" \
  "$GRAMMAR_DIR/MyLangV4Parser.g4"

echo "Done. Generated files are in $OUT_DIR/"
