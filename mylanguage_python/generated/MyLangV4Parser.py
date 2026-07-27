# Generated from grammar/MyLangV4Parser.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,45,243,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,1,0,1,0,1,0,1,
        0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,5,1,50,8,1,10,1,12,1,53,9,1,1,1,1,
        1,1,1,1,1,1,2,1,2,1,2,1,2,1,3,1,3,1,3,1,4,1,4,5,4,68,8,4,10,4,12,
        4,71,9,4,1,4,1,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,83,8,5,1,6,
        1,6,1,6,1,6,1,6,1,6,1,7,1,7,1,7,1,7,1,7,1,7,3,7,97,8,7,1,8,1,8,1,
        8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,1,8,3,8,115,8,
        8,1,9,1,9,1,9,1,9,1,9,1,9,1,9,1,9,5,9,125,8,9,10,9,12,9,128,9,9,
        3,9,130,8,9,1,9,1,9,1,9,1,10,1,10,1,10,1,10,1,10,1,10,5,10,141,8,
        10,10,10,12,10,144,9,10,3,10,146,8,10,1,10,1,10,1,11,1,11,1,11,1,
        11,1,12,1,12,1,12,1,13,1,13,1,13,1,14,1,14,1,14,1,15,1,15,1,15,1,
        16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,3,
        16,179,8,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,
        16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,
        16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,16,1,
        16,1,16,1,16,5,16,220,8,16,10,16,12,16,223,9,16,1,17,1,17,1,17,1,
        17,1,17,1,17,1,17,1,17,1,17,1,17,3,17,235,8,17,1,18,1,18,1,18,1,
        18,3,18,241,8,18,1,18,0,1,32,19,0,2,4,6,8,10,12,14,16,18,20,22,24,
        26,28,30,32,34,36,0,1,1,1,1,1,267,0,38,1,0,0,0,2,43,1,0,0,0,4,58,
        1,0,0,0,6,62,1,0,0,0,8,65,1,0,0,0,10,74,1,0,0,0,12,84,1,0,0,0,14,
        96,1,0,0,0,16,114,1,0,0,0,18,116,1,0,0,0,20,134,1,0,0,0,22,149,1,
        0,0,0,24,153,1,0,0,0,26,156,1,0,0,0,28,159,1,0,0,0,30,162,1,0,0,
        0,32,178,1,0,0,0,34,234,1,0,0,0,36,240,1,0,0,0,38,39,5,28,0,0,39,
        40,5,25,0,0,40,41,5,43,0,0,41,42,7,0,0,0,42,1,1,0,0,0,43,44,5,24,
        0,0,44,45,5,25,0,0,45,46,5,45,0,0,46,47,5,43,0,0,47,51,5,35,0,0,
        48,50,3,18,9,0,49,48,1,0,0,0,50,53,1,0,0,0,51,49,1,0,0,0,51,52,1,
        0,0,0,52,54,1,0,0,0,53,51,1,0,0,0,54,55,3,8,4,0,55,56,5,36,0,0,56,
        57,7,0,0,0,57,3,1,0,0,0,58,59,5,43,0,0,59,60,5,2,0,0,60,61,3,32,
        16,0,61,5,1,0,0,0,62,63,5,32,0,0,63,64,3,32,16,0,64,7,1,0,0,0,65,
        69,5,35,0,0,66,68,3,16,8,0,67,66,1,0,0,0,68,71,1,0,0,0,69,67,1,0,
        0,0,69,70,1,0,0,0,70,72,1,0,0,0,71,69,1,0,0,0,72,73,5,36,0,0,73,
        9,1,0,0,0,74,75,5,27,0,0,75,76,5,14,0,0,76,77,3,32,16,0,77,78,5,
        15,0,0,78,79,5,29,0,0,79,82,3,8,4,0,80,81,5,30,0,0,81,83,3,8,4,0,
        82,80,1,0,0,0,82,83,1,0,0,0,83,11,1,0,0,0,84,85,5,23,0,0,85,86,5,
        14,0,0,86,87,3,32,16,0,87,88,5,15,0,0,88,89,3,8,4,0,89,13,1,0,0,
        0,90,97,5,33,0,0,91,92,5,33,0,0,92,97,3,32,16,0,93,94,5,33,0,0,94,
        95,5,37,0,0,95,97,3,32,16,0,96,90,1,0,0,0,96,91,1,0,0,0,96,93,1,
        0,0,0,97,15,1,0,0,0,98,99,3,4,2,0,99,100,5,38,0,0,100,115,1,0,0,
        0,101,102,3,6,3,0,102,103,5,38,0,0,103,115,1,0,0,0,104,105,3,14,
        7,0,105,106,5,38,0,0,106,115,1,0,0,0,107,108,3,32,16,0,108,109,5,
        38,0,0,109,115,1,0,0,0,110,115,3,8,4,0,111,115,3,10,5,0,112,115,
        3,12,6,0,113,115,3,18,9,0,114,98,1,0,0,0,114,101,1,0,0,0,114,104,
        1,0,0,0,114,107,1,0,0,0,114,110,1,0,0,0,114,111,1,0,0,0,114,112,
        1,0,0,0,114,113,1,0,0,0,115,17,1,0,0,0,116,117,5,24,0,0,117,118,
        5,26,0,0,118,119,5,45,0,0,119,120,5,43,0,0,120,129,5,14,0,0,121,
        126,5,43,0,0,122,123,5,44,0,0,123,125,5,43,0,0,124,122,1,0,0,0,125,
        128,1,0,0,0,126,124,1,0,0,0,126,127,1,0,0,0,127,130,1,0,0,0,128,
        126,1,0,0,0,129,121,1,0,0,0,129,130,1,0,0,0,130,131,1,0,0,0,131,
        132,5,15,0,0,132,133,3,8,4,0,133,19,1,0,0,0,134,135,5,31,0,0,135,
        136,5,43,0,0,136,145,5,14,0,0,137,142,3,32,16,0,138,139,5,44,0,0,
        139,141,3,32,16,0,140,138,1,0,0,0,141,144,1,0,0,0,142,140,1,0,0,
        0,142,143,1,0,0,0,143,146,1,0,0,0,144,142,1,0,0,0,145,137,1,0,0,
        0,145,146,1,0,0,0,146,147,1,0,0,0,147,148,5,15,0,0,148,21,1,0,0,
        0,149,150,5,14,0,0,150,151,3,32,16,0,151,152,5,15,0,0,152,23,1,0,
        0,0,153,154,5,8,0,0,154,155,3,32,16,0,155,25,1,0,0,0,156,157,5,3,
        0,0,157,158,3,32,16,0,158,27,1,0,0,0,159,160,5,5,0,0,160,161,3,32,
        16,0,161,29,1,0,0,0,162,163,5,4,0,0,163,164,3,32,16,0,164,31,1,0,
        0,0,165,166,6,16,-1,0,166,179,3,22,11,0,167,179,5,34,0,0,168,179,
        3,30,15,0,169,179,5,41,0,0,170,179,5,42,0,0,171,179,3,24,12,0,172,
        179,3,26,13,0,173,179,3,28,14,0,174,179,3,34,17,0,175,179,3,36,18,
        0,176,179,5,43,0,0,177,179,3,20,10,0,178,165,1,0,0,0,178,167,1,0,
        0,0,178,168,1,0,0,0,178,169,1,0,0,0,178,170,1,0,0,0,178,171,1,0,
        0,0,178,172,1,0,0,0,178,173,1,0,0,0,178,174,1,0,0,0,178,175,1,0,
        0,0,178,176,1,0,0,0,178,177,1,0,0,0,179,221,1,0,0,0,180,181,10,22,
        0,0,181,182,5,4,0,0,182,220,3,32,16,22,183,184,10,21,0,0,184,185,
        5,11,0,0,185,220,3,32,16,22,186,187,10,20,0,0,187,188,5,12,0,0,188,
        220,3,32,16,21,189,190,10,19,0,0,190,191,5,13,0,0,191,220,3,32,16,
        20,192,193,10,18,0,0,193,194,5,3,0,0,194,220,3,32,16,19,195,196,
        10,17,0,0,196,197,5,8,0,0,197,220,3,32,16,18,198,199,10,16,0,0,199,
        200,5,22,0,0,200,220,3,32,16,17,201,202,10,15,0,0,202,203,5,21,0,
        0,203,220,3,32,16,16,204,205,10,14,0,0,205,206,5,16,0,0,206,220,
        3,32,16,15,207,208,10,13,0,0,208,209,5,17,0,0,209,220,3,32,16,14,
        210,211,10,12,0,0,211,212,5,20,0,0,212,220,3,32,16,13,213,214,10,
        11,0,0,214,215,5,18,0,0,215,220,3,32,16,12,216,217,10,10,0,0,217,
        218,5,19,0,0,218,220,3,32,16,11,219,180,1,0,0,0,219,183,1,0,0,0,
        219,186,1,0,0,0,219,189,1,0,0,0,219,192,1,0,0,0,219,195,1,0,0,0,
        219,198,1,0,0,0,219,201,1,0,0,0,219,204,1,0,0,0,219,207,1,0,0,0,
        219,210,1,0,0,0,219,213,1,0,0,0,219,216,1,0,0,0,220,223,1,0,0,0,
        221,219,1,0,0,0,221,222,1,0,0,0,222,33,1,0,0,0,223,221,1,0,0,0,224,
        225,5,43,0,0,225,235,5,6,0,0,226,227,5,43,0,0,227,228,5,7,0,0,228,
        235,3,32,16,0,229,230,5,43,0,0,230,235,5,9,0,0,231,232,5,43,0,0,
        232,233,5,10,0,0,233,235,3,32,16,0,234,224,1,0,0,0,234,226,1,0,0,
        0,234,229,1,0,0,0,234,231,1,0,0,0,235,35,1,0,0,0,236,237,5,6,0,0,
        237,241,5,43,0,0,238,239,5,9,0,0,239,241,5,43,0,0,240,236,1,0,0,
        0,240,238,1,0,0,0,241,37,1,0,0,0,14,51,69,82,96,114,126,129,142,
        145,178,219,221,234,240
    ]

class MyLangV4Parser ( Parser ):

    grammarFileName = "MyLangV4Parser.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'end'", "':='", "'+'", "'^'", "'`'", 
                     "'++'", "'+='", "'-'", "'--'", "'-='", "'*'", "'/'", 
                     "'%'", "'('", "')'", "'=='", "'>'", "'<'", "'<='", 
                     "'=>'", "'OR'", "'AND'", "'while'", "'declare'", "'program'", 
                     "'function'", "'if'", "'run'", "'then'", "'else'", 
                     "'call'", "'return'", "'print'", "<INVALID>", "'{'", 
                     "'}'", "'!'", "';'", "<INVALID>", "<INVALID>", "<INVALID>", 
                     "<INVALID>", "<INVALID>", "','", "':'" ]

    symbolicNames = [ "<INVALID>", "ENDP", "ASSIGN", "PLUS", "CARET", "LQ", 
                      "PLUS_PLUS", "PLUS_EQUALS", "MINUS", "MINUS_MINUS", 
                      "MINUS_EQUALS", "MULTIPLY", "DIVIDE", "MOD", "LPAREN", 
                      "RPAREN", "EQUALS", "GT", "LT", "LTEQ", "GTEQ", "OR", 
                      "AND", "WHILE", "DECLARE", "PROGRAM", "FUNCTION", 
                      "IF", "RUN", "THEN", "ELSE", "CALL", "RETURN", "PRINT", 
                      "STRING", "LCURLY", "RCURLY", "EXCLAIM", "SEMI", "WS", 
                      "COMMENT", "INT", "FLOAT", "IDENTIFIER", "COMMA", 
                      "COLON" ]

    RULE_runprogram = 0
    RULE_program = 1
    RULE_assignment = 2
    RULE_returnstatement = 3
    RULE_blockstatement = 4
    RULE_ifstatement = 5
    RULE_whilestatement = 6
    RULE_printstatement = 7
    RULE_statement = 8
    RULE_funcdecl = 9
    RULE_funccall = 10
    RULE_parenexpression = 11
    RULE_negateexpression = 12
    RULE_posateexpression = 13
    RULE_abs_expression = 14
    RULE_ucase = 15
    RULE_expression = 16
    RULE_varinc = 17
    RULE_incvar = 18

    ruleNames =  [ "runprogram", "program", "assignment", "returnstatement", 
                   "blockstatement", "ifstatement", "whilestatement", "printstatement", 
                   "statement", "funcdecl", "funccall", "parenexpression", 
                   "negateexpression", "posateexpression", "abs_expression", 
                   "ucase", "expression", "varinc", "incvar" ]

    EOF = Token.EOF
    ENDP=1
    ASSIGN=2
    PLUS=3
    CARET=4
    LQ=5
    PLUS_PLUS=6
    PLUS_EQUALS=7
    MINUS=8
    MINUS_MINUS=9
    MINUS_EQUALS=10
    MULTIPLY=11
    DIVIDE=12
    MOD=13
    LPAREN=14
    RPAREN=15
    EQUALS=16
    GT=17
    LT=18
    LTEQ=19
    GTEQ=20
    OR=21
    AND=22
    WHILE=23
    DECLARE=24
    PROGRAM=25
    FUNCTION=26
    IF=27
    RUN=28
    THEN=29
    ELSE=30
    CALL=31
    RETURN=32
    PRINT=33
    STRING=34
    LCURLY=35
    RCURLY=36
    EXCLAIM=37
    SEMI=38
    WS=39
    COMMENT=40
    INT=41
    FLOAT=42
    IDENTIFIER=43
    COMMA=44
    COLON=45

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class RunprogramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RUN(self):
            return self.getToken(MyLangV4Parser.RUN, 0)

        def PROGRAM(self):
            return self.getToken(MyLangV4Parser.PROGRAM, 0)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def ENDP(self):
            return self.getToken(MyLangV4Parser.ENDP, 0)

        def EOF(self):
            return self.getToken(MyLangV4Parser.EOF, 0)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_runprogram

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRunprogram" ):
                listener.enterRunprogram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRunprogram" ):
                listener.exitRunprogram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRunprogram" ):
                return visitor.visitRunprogram(self)
            else:
                return visitor.visitChildren(self)




    def runprogram(self):

        localctx = MyLangV4Parser.RunprogramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_runprogram)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 38
            self.match(MyLangV4Parser.RUN)
            self.state = 39
            self.match(MyLangV4Parser.PROGRAM)
            self.state = 40
            self.match(MyLangV4Parser.IDENTIFIER)
            self.state = 41
            _la = self._input.LA(1)
            if not(_la==-1 or _la==1):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.progname = None # Token

        def DECLARE(self):
            return self.getToken(MyLangV4Parser.DECLARE, 0)

        def PROGRAM(self):
            return self.getToken(MyLangV4Parser.PROGRAM, 0)

        def COLON(self):
            return self.getToken(MyLangV4Parser.COLON, 0)

        def LCURLY(self):
            return self.getToken(MyLangV4Parser.LCURLY, 0)

        def blockstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.BlockstatementContext,0)


        def RCURLY(self):
            return self.getToken(MyLangV4Parser.RCURLY, 0)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def ENDP(self):
            return self.getToken(MyLangV4Parser.ENDP, 0)

        def EOF(self):
            return self.getToken(MyLangV4Parser.EOF, 0)

        def funcdecl(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.FuncdeclContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.FuncdeclContext,i)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = MyLangV4Parser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 43
            self.match(MyLangV4Parser.DECLARE)
            self.state = 44
            self.match(MyLangV4Parser.PROGRAM)
            self.state = 45
            self.match(MyLangV4Parser.COLON)
            self.state = 46
            localctx.progname = self.match(MyLangV4Parser.IDENTIFIER)
            self.state = 47
            self.match(MyLangV4Parser.LCURLY)
            self.state = 51
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==24:
                self.state = 48
                self.funcdecl()
                self.state = 53
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 54
            self.blockstatement()
            self.state = 55
            self.match(MyLangV4Parser.RCURLY)
            self.state = 56
            _la = self._input.LA(1)
            if not(_la==-1 or _la==1):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class AssignmentContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def ASSIGN(self):
            return self.getToken(MyLangV4Parser.ASSIGN, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_assignment

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAssignment" ):
                listener.enterAssignment(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAssignment" ):
                listener.exitAssignment(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAssignment" ):
                return visitor.visitAssignment(self)
            else:
                return visitor.visitChildren(self)




    def assignment(self):

        localctx = MyLangV4Parser.AssignmentContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_assignment)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 58
            self.match(MyLangV4Parser.IDENTIFIER)
            self.state = 59
            self.match(MyLangV4Parser.ASSIGN)
            self.state = 60
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnstatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def RETURN(self):
            return self.getToken(MyLangV4Parser.RETURN, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_returnstatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturnstatement" ):
                listener.enterReturnstatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturnstatement" ):
                listener.exitReturnstatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnstatement" ):
                return visitor.visitReturnstatement(self)
            else:
                return visitor.visitChildren(self)




    def returnstatement(self):

        localctx = MyLangV4Parser.ReturnstatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_returnstatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 62
            self.match(MyLangV4Parser.RETURN)
            self.state = 63
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockstatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LCURLY(self):
            return self.getToken(MyLangV4Parser.LCURLY, 0)

        def RCURLY(self):
            return self.getToken(MyLangV4Parser.RCURLY, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.StatementContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.StatementContext,i)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_blockstatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlockstatement" ):
                listener.enterBlockstatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlockstatement" ):
                listener.exitBlockstatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlockstatement" ):
                return visitor.visitBlockstatement(self)
            else:
                return visitor.visitChildren(self)




    def blockstatement(self):

        localctx = MyLangV4Parser.BlockstatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_blockstatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 65
            self.match(MyLangV4Parser.LCURLY)
            self.state = 69
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 15459894182776) != 0):
                self.state = 66
                self.statement()
                self.state = 71
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 72
            self.match(MyLangV4Parser.RCURLY)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfstatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.condition = None # ExpressionContext
            self.thenpart = None # BlockstatementContext
            self.elsepart = None # BlockstatementContext

        def IF(self):
            return self.getToken(MyLangV4Parser.IF, 0)

        def LPAREN(self):
            return self.getToken(MyLangV4Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(MyLangV4Parser.RPAREN, 0)

        def THEN(self):
            return self.getToken(MyLangV4Parser.THEN, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def blockstatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.BlockstatementContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.BlockstatementContext,i)


        def ELSE(self):
            return self.getToken(MyLangV4Parser.ELSE, 0)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_ifstatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfstatement" ):
                listener.enterIfstatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfstatement" ):
                listener.exitIfstatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfstatement" ):
                return visitor.visitIfstatement(self)
            else:
                return visitor.visitChildren(self)




    def ifstatement(self):

        localctx = MyLangV4Parser.IfstatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_ifstatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 74
            self.match(MyLangV4Parser.IF)
            self.state = 75
            self.match(MyLangV4Parser.LPAREN)
            self.state = 76
            localctx.condition = self.expression(0)
            self.state = 77
            self.match(MyLangV4Parser.RPAREN)
            self.state = 78
            self.match(MyLangV4Parser.THEN)
            self.state = 79
            localctx.thenpart = self.blockstatement()
            self.state = 82
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==30:
                self.state = 80
                self.match(MyLangV4Parser.ELSE)
                self.state = 81
                localctx.elsepart = self.blockstatement()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhilestatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.condition = None # ExpressionContext
            self.dopart = None # BlockstatementContext

        def WHILE(self):
            return self.getToken(MyLangV4Parser.WHILE, 0)

        def LPAREN(self):
            return self.getToken(MyLangV4Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(MyLangV4Parser.RPAREN, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def blockstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.BlockstatementContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_whilestatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhilestatement" ):
                listener.enterWhilestatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhilestatement" ):
                listener.exitWhilestatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhilestatement" ):
                return visitor.visitWhilestatement(self)
            else:
                return visitor.visitChildren(self)




    def whilestatement(self):

        localctx = MyLangV4Parser.WhilestatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_whilestatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 84
            self.match(MyLangV4Parser.WHILE)
            self.state = 85
            self.match(MyLangV4Parser.LPAREN)
            self.state = 86
            localctx.condition = self.expression(0)
            self.state = 87
            self.match(MyLangV4Parser.RPAREN)
            self.state = 88
            localctx.dopart = self.blockstatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintstatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PRINT(self):
            return self.getToken(MyLangV4Parser.PRINT, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def EXCLAIM(self):
            return self.getToken(MyLangV4Parser.EXCLAIM, 0)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_printstatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrintstatement" ):
                listener.enterPrintstatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrintstatement" ):
                listener.exitPrintstatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintstatement" ):
                return visitor.visitPrintstatement(self)
            else:
                return visitor.visitChildren(self)




    def printstatement(self):

        localctx = MyLangV4Parser.PrintstatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_printstatement)
        try:
            self.state = 96
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,3,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 90
                self.match(MyLangV4Parser.PRINT)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 91
                self.match(MyLangV4Parser.PRINT)
                self.state = 92
                self.expression(0)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 93
                self.match(MyLangV4Parser.PRINT)
                self.state = 94
                self.match(MyLangV4Parser.EXCLAIM)
                self.state = 95
                self.expression(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def assignment(self):
            return self.getTypedRuleContext(MyLangV4Parser.AssignmentContext,0)


        def SEMI(self):
            return self.getToken(MyLangV4Parser.SEMI, 0)

        def returnstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.ReturnstatementContext,0)


        def printstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.PrintstatementContext,0)


        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def blockstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.BlockstatementContext,0)


        def ifstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.IfstatementContext,0)


        def whilestatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.WhilestatementContext,0)


        def funcdecl(self):
            return self.getTypedRuleContext(MyLangV4Parser.FuncdeclContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = MyLangV4Parser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_statement)
        try:
            self.state = 114
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,4,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 98
                self.assignment()
                self.state = 99
                self.match(MyLangV4Parser.SEMI)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 101
                self.returnstatement()
                self.state = 102
                self.match(MyLangV4Parser.SEMI)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 104
                self.printstatement()
                self.state = 105
                self.match(MyLangV4Parser.SEMI)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 107
                self.expression(0)
                self.state = 108
                self.match(MyLangV4Parser.SEMI)
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 110
                self.blockstatement()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 111
                self.ifstatement()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 112
                self.whilestatement()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 113
                self.funcdecl()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FuncdeclContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.funcname = None # Token
            self._IDENTIFIER = None # Token
            self.params = list() # of Tokens

        def DECLARE(self):
            return self.getToken(MyLangV4Parser.DECLARE, 0)

        def FUNCTION(self):
            return self.getToken(MyLangV4Parser.FUNCTION, 0)

        def COLON(self):
            return self.getToken(MyLangV4Parser.COLON, 0)

        def LPAREN(self):
            return self.getToken(MyLangV4Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(MyLangV4Parser.RPAREN, 0)

        def blockstatement(self):
            return self.getTypedRuleContext(MyLangV4Parser.BlockstatementContext,0)


        def IDENTIFIER(self, i:int=None):
            if i is None:
                return self.getTokens(MyLangV4Parser.IDENTIFIER)
            else:
                return self.getToken(MyLangV4Parser.IDENTIFIER, i)

        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MyLangV4Parser.COMMA)
            else:
                return self.getToken(MyLangV4Parser.COMMA, i)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_funcdecl

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFuncdecl" ):
                listener.enterFuncdecl(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFuncdecl" ):
                listener.exitFuncdecl(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncdecl" ):
                return visitor.visitFuncdecl(self)
            else:
                return visitor.visitChildren(self)




    def funcdecl(self):

        localctx = MyLangV4Parser.FuncdeclContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_funcdecl)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 116
            self.match(MyLangV4Parser.DECLARE)
            self.state = 117
            self.match(MyLangV4Parser.FUNCTION)
            self.state = 118
            self.match(MyLangV4Parser.COLON)
            self.state = 119
            localctx.funcname = self.match(MyLangV4Parser.IDENTIFIER)
            self.state = 120
            self.match(MyLangV4Parser.LPAREN)
            self.state = 129
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==43:
                self.state = 121
                localctx._IDENTIFIER = self.match(MyLangV4Parser.IDENTIFIER)
                localctx.params.append(localctx._IDENTIFIER)
                self.state = 126
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==44:
                    self.state = 122
                    self.match(MyLangV4Parser.COMMA)
                    self.state = 123
                    localctx._IDENTIFIER = self.match(MyLangV4Parser.IDENTIFIER)
                    localctx.params.append(localctx._IDENTIFIER)
                    self.state = 128
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 131
            self.match(MyLangV4Parser.RPAREN)
            self.state = 132
            self.blockstatement()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunccallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser
            self.funcname = None # Token
            self._expression = None # ExpressionContext
            self.args = list() # of ExpressionContexts

        def CALL(self):
            return self.getToken(MyLangV4Parser.CALL, 0)

        def LPAREN(self):
            return self.getToken(MyLangV4Parser.LPAREN, 0)

        def RPAREN(self):
            return self.getToken(MyLangV4Parser.RPAREN, 0)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def COMMA(self, i:int=None):
            if i is None:
                return self.getTokens(MyLangV4Parser.COMMA)
            else:
                return self.getToken(MyLangV4Parser.COMMA, i)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_funccall

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunccall" ):
                listener.enterFunccall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunccall" ):
                listener.exitFunccall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunccall" ):
                return visitor.visitFunccall(self)
            else:
                return visitor.visitChildren(self)




    def funccall(self):

        localctx = MyLangV4Parser.FunccallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_funccall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 134
            self.match(MyLangV4Parser.CALL)
            self.state = 135
            localctx.funcname = self.match(MyLangV4Parser.IDENTIFIER)
            self.state = 136
            self.match(MyLangV4Parser.LPAREN)
            self.state = 145
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 15412490158968) != 0):
                self.state = 137
                localctx._expression = self.expression(0)
                localctx.args.append(localctx._expression)
                self.state = 142
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                while _la==44:
                    self.state = 138
                    self.match(MyLangV4Parser.COMMA)
                    self.state = 139
                    localctx._expression = self.expression(0)
                    localctx.args.append(localctx._expression)
                    self.state = 144
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)



            self.state = 147
            self.match(MyLangV4Parser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParenexpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LPAREN(self):
            return self.getToken(MyLangV4Parser.LPAREN, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def RPAREN(self):
            return self.getToken(MyLangV4Parser.RPAREN, 0)

        def getRuleIndex(self):
            return MyLangV4Parser.RULE_parenexpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenexpression" ):
                listener.enterParenexpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenexpression" ):
                listener.exitParenexpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenexpression" ):
                return visitor.visitParenexpression(self)
            else:
                return visitor.visitChildren(self)




    def parenexpression(self):

        localctx = MyLangV4Parser.ParenexpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_parenexpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 149
            self.match(MyLangV4Parser.LPAREN)
            self.state = 150
            self.expression(0)
            self.state = 151
            self.match(MyLangV4Parser.RPAREN)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class NegateexpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def MINUS(self):
            return self.getToken(MyLangV4Parser.MINUS, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_negateexpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNegateexpression" ):
                listener.enterNegateexpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNegateexpression" ):
                listener.exitNegateexpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNegateexpression" ):
                return visitor.visitNegateexpression(self)
            else:
                return visitor.visitChildren(self)




    def negateexpression(self):

        localctx = MyLangV4Parser.NegateexpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_negateexpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 153
            self.match(MyLangV4Parser.MINUS)
            self.state = 154
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PosateexpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def PLUS(self):
            return self.getToken(MyLangV4Parser.PLUS, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_posateexpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPosateexpression" ):
                listener.enterPosateexpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPosateexpression" ):
                listener.exitPosateexpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPosateexpression" ):
                return visitor.visitPosateexpression(self)
            else:
                return visitor.visitChildren(self)




    def posateexpression(self):

        localctx = MyLangV4Parser.PosateexpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_posateexpression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 156
            self.match(MyLangV4Parser.PLUS)
            self.state = 157
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class Abs_expressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def LQ(self):
            return self.getToken(MyLangV4Parser.LQ, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_abs_expression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAbs_expression" ):
                listener.enterAbs_expression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAbs_expression" ):
                listener.exitAbs_expression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAbs_expression" ):
                return visitor.visitAbs_expression(self)
            else:
                return visitor.visitChildren(self)




    def abs_expression(self):

        localctx = MyLangV4Parser.Abs_expressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_abs_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 159
            self.match(MyLangV4Parser.LQ)
            self.state = 160
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class UcaseContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def CARET(self):
            return self.getToken(MyLangV4Parser.CARET, 0)

        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_ucase

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUcase" ):
                listener.enterUcase(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUcase" ):
                listener.exitUcase(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUcase" ):
                return visitor.visitUcase(self)
            else:
                return visitor.visitChildren(self)




    def ucase(self):

        localctx = MyLangV4Parser.UcaseContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_ucase)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 162
            self.match(MyLangV4Parser.CARET)
            self.state = 163
            self.expression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_expression

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)


    class MinusContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def MINUS(self):
            return self.getToken(MyLangV4Parser.MINUS, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMinus" ):
                listener.enterMinus(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMinus" ):
                listener.exitMinus(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMinus" ):
                return visitor.visitMinus(self)
            else:
                return visitor.visitChildren(self)


    class ModContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def MOD(self):
            return self.getToken(MyLangV4Parser.MOD, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMod" ):
                listener.enterMod(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMod" ):
                listener.exitMod(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMod" ):
                return visitor.visitMod(self)
            else:
                return visitor.visitChildren(self)


    class StringContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def STRING(self):
            return self.getToken(MyLangV4Parser.STRING, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterString" ):
                listener.enterString(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitString" ):
                listener.exitString(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitString" ):
                return visitor.visitString(self)
            else:
                return visitor.visitChildren(self)


    class LteqContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def LTEQ(self):
            return self.getToken(MyLangV4Parser.LTEQ, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLteq" ):
                listener.enterLteq(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLteq" ):
                listener.exitLteq(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLteq" ):
                return visitor.visitLteq(self)
            else:
                return visitor.visitChildren(self)


    class FuncallexprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def funccall(self):
            return self.getTypedRuleContext(MyLangV4Parser.FunccallContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFuncallexpr" ):
                listener.enterFuncallexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFuncallexpr" ):
                listener.exitFuncallexpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFuncallexpr" ):
                return visitor.visitFuncallexpr(self)
            else:
                return visitor.visitChildren(self)


    class LtContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def LT(self):
            return self.getToken(MyLangV4Parser.LT, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLt" ):
                listener.enterLt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLt" ):
                listener.exitLt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLt" ):
                return visitor.visitLt(self)
            else:
                return visitor.visitChildren(self)


    class IncvarexprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def incvar(self):
            return self.getTypedRuleContext(MyLangV4Parser.IncvarContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIncvarexpr" ):
                listener.enterIncvarexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIncvarexpr" ):
                listener.exitIncvarexpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIncvarexpr" ):
                return visitor.visitIncvarexpr(self)
            else:
                return visitor.visitChildren(self)


    class FloatContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def FLOAT(self):
            return self.getToken(MyLangV4Parser.FLOAT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFloat" ):
                listener.enterFloat(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFloat" ):
                listener.exitFloat(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFloat" ):
                return visitor.visitFloat(self)
            else:
                return visitor.visitChildren(self)


    class PosateContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def posateexpression(self):
            return self.getTypedRuleContext(MyLangV4Parser.PosateexpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPosate" ):
                listener.enterPosate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPosate" ):
                listener.exitPosate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPosate" ):
                return visitor.visitPosate(self)
            else:
                return visitor.visitChildren(self)


    class AndContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def AND(self):
            return self.getToken(MyLangV4Parser.AND, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAnd" ):
                listener.enterAnd(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAnd" ):
                listener.exitAnd(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAnd" ):
                return visitor.visitAnd(self)
            else:
                return visitor.visitChildren(self)


    class VarincexprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def varinc(self):
            return self.getTypedRuleContext(MyLangV4Parser.VarincContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarincexpr" ):
                listener.enterVarincexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarincexpr" ):
                listener.exitVarincexpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarincexpr" ):
                return visitor.visitVarincexpr(self)
            else:
                return visitor.visitChildren(self)


    class DivideContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def DIVIDE(self):
            return self.getToken(MyLangV4Parser.DIVIDE, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterDivide" ):
                listener.enterDivide(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitDivide" ):
                listener.exitDivide(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitDivide" ):
                return visitor.visitDivide(self)
            else:
                return visitor.visitChildren(self)


    class StringucaseContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def ucase(self):
            return self.getTypedRuleContext(MyLangV4Parser.UcaseContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStringucase" ):
                listener.enterStringucase(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStringucase" ):
                listener.exitStringucase(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStringucase" ):
                return visitor.visitStringucase(self)
            else:
                return visitor.visitChildren(self)


    class ExpContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def CARET(self):
            return self.getToken(MyLangV4Parser.CARET, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExp" ):
                listener.enterExp(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExp" ):
                listener.exitExp(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExp" ):
                return visitor.visitExp(self)
            else:
                return visitor.visitChildren(self)


    class MultiplyContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def MULTIPLY(self):
            return self.getToken(MyLangV4Parser.MULTIPLY, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultiply" ):
                listener.enterMultiply(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultiply" ):
                listener.exitMultiply(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiply" ):
                return visitor.visitMultiply(self)
            else:
                return visitor.visitChildren(self)


    class ParenexprContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def parenexpression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ParenexpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParenexpr" ):
                listener.enterParenexpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParenexpr" ):
                listener.exitParenexpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParenexpr" ):
                return visitor.visitParenexpr(self)
            else:
                return visitor.visitChildren(self)


    class VarcallContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarcall" ):
                listener.enterVarcall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarcall" ):
                listener.exitVarcall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarcall" ):
                return visitor.visitVarcall(self)
            else:
                return visitor.visitChildren(self)


    class OrContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def OR(self):
            return self.getToken(MyLangV4Parser.OR, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterOr" ):
                listener.enterOr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitOr" ):
                listener.exitOr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitOr" ):
                return visitor.visitOr(self)
            else:
                return visitor.visitChildren(self)


    class GteqContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def GTEQ(self):
            return self.getToken(MyLangV4Parser.GTEQ, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGteq" ):
                listener.enterGteq(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGteq" ):
                listener.exitGteq(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGteq" ):
                return visitor.visitGteq(self)
            else:
                return visitor.visitChildren(self)


    class GtContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def GT(self):
            return self.getToken(MyLangV4Parser.GT, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterGt" ):
                listener.enterGt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitGt" ):
                listener.exitGt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitGt" ):
                return visitor.visitGt(self)
            else:
                return visitor.visitChildren(self)


    class IntContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def INT(self):
            return self.getToken(MyLangV4Parser.INT, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterInt" ):
                listener.enterInt(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitInt" ):
                listener.exitInt(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitInt" ):
                return visitor.visitInt(self)
            else:
                return visitor.visitChildren(self)


    class PlusContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def PLUS(self):
            return self.getToken(MyLangV4Parser.PLUS, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPlus" ):
                listener.enterPlus(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPlus" ):
                listener.exitPlus(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPlus" ):
                return visitor.visitPlus(self)
            else:
                return visitor.visitChildren(self)


    class AbsContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def abs_expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.Abs_expressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAbs" ):
                listener.enterAbs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAbs" ):
                listener.exitAbs(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAbs" ):
                return visitor.visitAbs(self)
            else:
                return visitor.visitChildren(self)


    class NegateContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def negateexpression(self):
            return self.getTypedRuleContext(MyLangV4Parser.NegateexpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterNegate" ):
                listener.enterNegate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitNegate" ):
                listener.exitNegate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitNegate" ):
                return visitor.visitNegate(self)
            else:
                return visitor.visitChildren(self)


    class EqualsContext(ExpressionContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.ExpressionContext
            super().__init__(parser)
            self.left = None # ExpressionContext
            self.right = None # ExpressionContext
            self.copyFrom(ctx)

        def EQUALS(self):
            return self.getToken(MyLangV4Parser.EQUALS, 0)
        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(MyLangV4Parser.ExpressionContext)
            else:
                return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,i)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEquals" ):
                listener.enterEquals(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEquals" ):
                listener.exitEquals(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEquals" ):
                return visitor.visitEquals(self)
            else:
                return visitor.visitChildren(self)



    def expression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = MyLangV4Parser.ExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 32
        self.enterRecursionRule(localctx, 32, self.RULE_expression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 178
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,9,self._ctx)
            if la_ == 1:
                localctx = MyLangV4Parser.ParenexprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx

                self.state = 166
                self.parenexpression()
                pass

            elif la_ == 2:
                localctx = MyLangV4Parser.StringContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 167
                self.match(MyLangV4Parser.STRING)
                pass

            elif la_ == 3:
                localctx = MyLangV4Parser.StringucaseContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 168
                self.ucase()
                pass

            elif la_ == 4:
                localctx = MyLangV4Parser.IntContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 169
                self.match(MyLangV4Parser.INT)
                pass

            elif la_ == 5:
                localctx = MyLangV4Parser.FloatContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 170
                self.match(MyLangV4Parser.FLOAT)
                pass

            elif la_ == 6:
                localctx = MyLangV4Parser.NegateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 171
                self.negateexpression()
                pass

            elif la_ == 7:
                localctx = MyLangV4Parser.PosateContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 172
                self.posateexpression()
                pass

            elif la_ == 8:
                localctx = MyLangV4Parser.AbsContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 173
                self.abs_expression()
                pass

            elif la_ == 9:
                localctx = MyLangV4Parser.VarincexprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 174
                self.varinc()
                pass

            elif la_ == 10:
                localctx = MyLangV4Parser.IncvarexprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 175
                self.incvar()
                pass

            elif la_ == 11:
                localctx = MyLangV4Parser.VarcallContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 176
                self.match(MyLangV4Parser.IDENTIFIER)
                pass

            elif la_ == 12:
                localctx = MyLangV4Parser.FuncallexprContext(self, localctx)
                self._ctx = localctx
                _prevctx = localctx
                self.state = 177
                self.funccall()
                pass


            self._ctx.stop = self._input.LT(-1)
            self.state = 221
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,11,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 219
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,10,self._ctx)
                    if la_ == 1:
                        localctx = MyLangV4Parser.ExpContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 180
                        if not self.precpred(self._ctx, 22):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 22)")
                        self.state = 181
                        self.match(MyLangV4Parser.CARET)
                        self.state = 182
                        localctx.right = self.expression(22)
                        pass

                    elif la_ == 2:
                        localctx = MyLangV4Parser.MultiplyContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 183
                        if not self.precpred(self._ctx, 21):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 21)")
                        self.state = 184
                        self.match(MyLangV4Parser.MULTIPLY)
                        self.state = 185
                        localctx.right = self.expression(22)
                        pass

                    elif la_ == 3:
                        localctx = MyLangV4Parser.DivideContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 186
                        if not self.precpred(self._ctx, 20):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 20)")
                        self.state = 187
                        self.match(MyLangV4Parser.DIVIDE)
                        self.state = 188
                        localctx.right = self.expression(21)
                        pass

                    elif la_ == 4:
                        localctx = MyLangV4Parser.ModContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 189
                        if not self.precpred(self._ctx, 19):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 19)")
                        self.state = 190
                        self.match(MyLangV4Parser.MOD)
                        self.state = 191
                        localctx.right = self.expression(20)
                        pass

                    elif la_ == 5:
                        localctx = MyLangV4Parser.PlusContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 192
                        if not self.precpred(self._ctx, 18):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 18)")
                        self.state = 193
                        self.match(MyLangV4Parser.PLUS)
                        self.state = 194
                        localctx.right = self.expression(19)
                        pass

                    elif la_ == 6:
                        localctx = MyLangV4Parser.MinusContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 195
                        if not self.precpred(self._ctx, 17):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 17)")
                        self.state = 196
                        self.match(MyLangV4Parser.MINUS)
                        self.state = 197
                        localctx.right = self.expression(18)
                        pass

                    elif la_ == 7:
                        localctx = MyLangV4Parser.AndContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 198
                        if not self.precpred(self._ctx, 16):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 16)")
                        self.state = 199
                        self.match(MyLangV4Parser.AND)
                        self.state = 200
                        localctx.right = self.expression(17)
                        pass

                    elif la_ == 8:
                        localctx = MyLangV4Parser.OrContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 201
                        if not self.precpred(self._ctx, 15):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 15)")
                        self.state = 202
                        self.match(MyLangV4Parser.OR)
                        self.state = 203
                        localctx.right = self.expression(16)
                        pass

                    elif la_ == 9:
                        localctx = MyLangV4Parser.EqualsContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 204
                        if not self.precpred(self._ctx, 14):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 14)")
                        self.state = 205
                        self.match(MyLangV4Parser.EQUALS)
                        self.state = 206
                        localctx.right = self.expression(15)
                        pass

                    elif la_ == 10:
                        localctx = MyLangV4Parser.GtContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 207
                        if not self.precpred(self._ctx, 13):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 13)")
                        self.state = 208
                        self.match(MyLangV4Parser.GT)
                        self.state = 209
                        localctx.right = self.expression(14)
                        pass

                    elif la_ == 11:
                        localctx = MyLangV4Parser.GteqContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 210
                        if not self.precpred(self._ctx, 12):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 12)")
                        self.state = 211
                        self.match(MyLangV4Parser.GTEQ)
                        self.state = 212
                        localctx.right = self.expression(13)
                        pass

                    elif la_ == 12:
                        localctx = MyLangV4Parser.LtContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 213
                        if not self.precpred(self._ctx, 11):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 11)")
                        self.state = 214
                        self.match(MyLangV4Parser.LT)
                        self.state = 215
                        localctx.right = self.expression(12)
                        pass

                    elif la_ == 13:
                        localctx = MyLangV4Parser.LteqContext(self, MyLangV4Parser.ExpressionContext(self, _parentctx, _parentState))
                        localctx.left = _prevctx
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_expression)
                        self.state = 216
                        if not self.precpred(self._ctx, 10):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 10)")
                        self.state = 217
                        self.match(MyLangV4Parser.LTEQ)
                        self.state = 218
                        localctx.right = self.expression(11)
                        pass

             
                self.state = 223
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,11,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class VarincContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_varinc

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class VarPlusEqualsContext(VarincContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.VarincContext
            super().__init__(parser)
            self.incval = None # ExpressionContext
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)
        def PLUS_EQUALS(self):
            return self.getToken(MyLangV4Parser.PLUS_EQUALS, 0)
        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarPlusEquals" ):
                listener.enterVarPlusEquals(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarPlusEquals" ):
                listener.exitVarPlusEquals(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarPlusEquals" ):
                return visitor.visitVarPlusEquals(self)
            else:
                return visitor.visitChildren(self)


    class VarPlusPlusContext(VarincContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.VarincContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)
        def PLUS_PLUS(self):
            return self.getToken(MyLangV4Parser.PLUS_PLUS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarPlusPlus" ):
                listener.enterVarPlusPlus(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarPlusPlus" ):
                listener.exitVarPlusPlus(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarPlusPlus" ):
                return visitor.visitVarPlusPlus(self)
            else:
                return visitor.visitChildren(self)


    class VarMinusEqualsContext(VarincContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.VarincContext
            super().__init__(parser)
            self.incval = None # ExpressionContext
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)
        def MINUS_EQUALS(self):
            return self.getToken(MyLangV4Parser.MINUS_EQUALS, 0)
        def expression(self):
            return self.getTypedRuleContext(MyLangV4Parser.ExpressionContext,0)


        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarMinusEquals" ):
                listener.enterVarMinusEquals(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarMinusEquals" ):
                listener.exitVarMinusEquals(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarMinusEquals" ):
                return visitor.visitVarMinusEquals(self)
            else:
                return visitor.visitChildren(self)


    class VarMinusMinusContext(VarincContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.VarincContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)
        def MINUS_MINUS(self):
            return self.getToken(MyLangV4Parser.MINUS_MINUS, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterVarMinusMinus" ):
                listener.enterVarMinusMinus(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitVarMinusMinus" ):
                listener.exitVarMinusMinus(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitVarMinusMinus" ):
                return visitor.visitVarMinusMinus(self)
            else:
                return visitor.visitChildren(self)



    def varinc(self):

        localctx = MyLangV4Parser.VarincContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_varinc)
        try:
            self.state = 234
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,12,self._ctx)
            if la_ == 1:
                localctx = MyLangV4Parser.VarPlusPlusContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 224
                self.match(MyLangV4Parser.IDENTIFIER)
                self.state = 225
                self.match(MyLangV4Parser.PLUS_PLUS)
                pass

            elif la_ == 2:
                localctx = MyLangV4Parser.VarPlusEqualsContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 226
                self.match(MyLangV4Parser.IDENTIFIER)
                self.state = 227
                self.match(MyLangV4Parser.PLUS_EQUALS)
                self.state = 228
                localctx.incval = self.expression(0)
                pass

            elif la_ == 3:
                localctx = MyLangV4Parser.VarMinusMinusContext(self, localctx)
                self.enterOuterAlt(localctx, 3)
                self.state = 229
                self.match(MyLangV4Parser.IDENTIFIER)
                self.state = 230
                self.match(MyLangV4Parser.MINUS_MINUS)
                pass

            elif la_ == 4:
                localctx = MyLangV4Parser.VarMinusEqualsContext(self, localctx)
                self.enterOuterAlt(localctx, 4)
                self.state = 231
                self.match(MyLangV4Parser.IDENTIFIER)
                self.state = 232
                self.match(MyLangV4Parser.MINUS_EQUALS)
                self.state = 233
                localctx.incval = self.expression(0)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IncvarContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser


        def getRuleIndex(self):
            return MyLangV4Parser.RULE_incvar

     
        def copyFrom(self, ctx:ParserRuleContext):
            super().copyFrom(ctx)



    class MinusMinusVarContext(IncvarContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.IncvarContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def MINUS_MINUS(self):
            return self.getToken(MyLangV4Parser.MINUS_MINUS, 0)
        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMinusMinusVar" ):
                listener.enterMinusMinusVar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMinusMinusVar" ):
                listener.exitMinusMinusVar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMinusMinusVar" ):
                return visitor.visitMinusMinusVar(self)
            else:
                return visitor.visitChildren(self)


    class PlusPlusVarContext(IncvarContext):

        def __init__(self, parser, ctx:ParserRuleContext): # actually a MyLangV4Parser.IncvarContext
            super().__init__(parser)
            self.copyFrom(ctx)

        def PLUS_PLUS(self):
            return self.getToken(MyLangV4Parser.PLUS_PLUS, 0)
        def IDENTIFIER(self):
            return self.getToken(MyLangV4Parser.IDENTIFIER, 0)

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPlusPlusVar" ):
                listener.enterPlusPlusVar(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPlusPlusVar" ):
                listener.exitPlusPlusVar(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPlusPlusVar" ):
                return visitor.visitPlusPlusVar(self)
            else:
                return visitor.visitChildren(self)



    def incvar(self):

        localctx = MyLangV4Parser.IncvarContext(self, self._ctx, self.state)
        self.enterRule(localctx, 36, self.RULE_incvar)
        try:
            self.state = 240
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [6]:
                localctx = MyLangV4Parser.PlusPlusVarContext(self, localctx)
                self.enterOuterAlt(localctx, 1)
                self.state = 236
                self.match(MyLangV4Parser.PLUS_PLUS)
                self.state = 237
                self.match(MyLangV4Parser.IDENTIFIER)
                pass
            elif token in [9]:
                localctx = MyLangV4Parser.MinusMinusVarContext(self, localctx)
                self.enterOuterAlt(localctx, 2)
                self.state = 238
                self.match(MyLangV4Parser.MINUS_MINUS)
                self.state = 239
                self.match(MyLangV4Parser.IDENTIFIER)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[16] = self.expression_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def expression_sempred(self, localctx:ExpressionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 22)
         

            if predIndex == 1:
                return self.precpred(self._ctx, 21)
         

            if predIndex == 2:
                return self.precpred(self._ctx, 20)
         

            if predIndex == 3:
                return self.precpred(self._ctx, 19)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 18)
         

            if predIndex == 5:
                return self.precpred(self._ctx, 17)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 16)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 15)
         

            if predIndex == 8:
                return self.precpred(self._ctx, 14)
         

            if predIndex == 9:
                return self.precpred(self._ctx, 13)
         

            if predIndex == 10:
                return self.precpred(self._ctx, 12)
         

            if predIndex == 11:
                return self.precpred(self._ctx, 11)
         

            if predIndex == 12:
                return self.precpred(self._ctx, 10)
         




