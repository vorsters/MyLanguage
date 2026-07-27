@echo off
REM -----------------------------------------------------------------------
REM generate.bat  –  Regenerate the Python ANTLR4 parser/lexer from grammar
REM
REM Prerequisites:
REM   - Java JRE 11+ on PATH
REM   - antlr-4.13.2-complete.jar placed in this folder  (or edit JAR below)
REM -----------------------------------------------------------------------

SET ANTLR_JAR=antlr-4.13.2-complete.jar
SET GRAMMAR_DIR=grammar
SET OUT_DIR=generated

IF NOT EXIST %ANTLR_JAR% (
    echo Downloading ANTLR4 tool jar...
    curl -L -o %ANTLR_JAR% https://www.antlr.org/download/antlr-4.13.2-complete.jar
)

echo Generating Python3 parser from grammar files...
java -jar %ANTLR_JAR% -Dlanguage=Python3 -visitor -o %OUT_DIR% %GRAMMAR_DIR%\MyLangV4Lexer.g4 %GRAMMAR_DIR%\MyLangV4Parser.g4

echo Done. Generated files are in %OUT_DIR%\
