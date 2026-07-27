# Generated from grammar/MyLangV4Parser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MyLangV4Parser import MyLangV4Parser
else:
    from MyLangV4Parser import MyLangV4Parser

# This class defines a complete listener for a parse tree produced by MyLangV4Parser.
class MyLangV4ParserListener(ParseTreeListener):

    # Enter a parse tree produced by MyLangV4Parser#runprogram.
    def enterRunprogram(self, ctx:MyLangV4Parser.RunprogramContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#runprogram.
    def exitRunprogram(self, ctx:MyLangV4Parser.RunprogramContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#program.
    def enterProgram(self, ctx:MyLangV4Parser.ProgramContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#program.
    def exitProgram(self, ctx:MyLangV4Parser.ProgramContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#assignment.
    def enterAssignment(self, ctx:MyLangV4Parser.AssignmentContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#assignment.
    def exitAssignment(self, ctx:MyLangV4Parser.AssignmentContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#returnstatement.
    def enterReturnstatement(self, ctx:MyLangV4Parser.ReturnstatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#returnstatement.
    def exitReturnstatement(self, ctx:MyLangV4Parser.ReturnstatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#blockstatement.
    def enterBlockstatement(self, ctx:MyLangV4Parser.BlockstatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#blockstatement.
    def exitBlockstatement(self, ctx:MyLangV4Parser.BlockstatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#ifstatement.
    def enterIfstatement(self, ctx:MyLangV4Parser.IfstatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#ifstatement.
    def exitIfstatement(self, ctx:MyLangV4Parser.IfstatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#whilestatement.
    def enterWhilestatement(self, ctx:MyLangV4Parser.WhilestatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#whilestatement.
    def exitWhilestatement(self, ctx:MyLangV4Parser.WhilestatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#printstatement.
    def enterPrintstatement(self, ctx:MyLangV4Parser.PrintstatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#printstatement.
    def exitPrintstatement(self, ctx:MyLangV4Parser.PrintstatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#statement.
    def enterStatement(self, ctx:MyLangV4Parser.StatementContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#statement.
    def exitStatement(self, ctx:MyLangV4Parser.StatementContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#funcdecl.
    def enterFuncdecl(self, ctx:MyLangV4Parser.FuncdeclContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#funcdecl.
    def exitFuncdecl(self, ctx:MyLangV4Parser.FuncdeclContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#funccall.
    def enterFunccall(self, ctx:MyLangV4Parser.FunccallContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#funccall.
    def exitFunccall(self, ctx:MyLangV4Parser.FunccallContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#parenexpression.
    def enterParenexpression(self, ctx:MyLangV4Parser.ParenexpressionContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#parenexpression.
    def exitParenexpression(self, ctx:MyLangV4Parser.ParenexpressionContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#negateexpression.
    def enterNegateexpression(self, ctx:MyLangV4Parser.NegateexpressionContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#negateexpression.
    def exitNegateexpression(self, ctx:MyLangV4Parser.NegateexpressionContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#posateexpression.
    def enterPosateexpression(self, ctx:MyLangV4Parser.PosateexpressionContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#posateexpression.
    def exitPosateexpression(self, ctx:MyLangV4Parser.PosateexpressionContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#abs_expression.
    def enterAbs_expression(self, ctx:MyLangV4Parser.Abs_expressionContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#abs_expression.
    def exitAbs_expression(self, ctx:MyLangV4Parser.Abs_expressionContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#ucase.
    def enterUcase(self, ctx:MyLangV4Parser.UcaseContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#ucase.
    def exitUcase(self, ctx:MyLangV4Parser.UcaseContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#minus.
    def enterMinus(self, ctx:MyLangV4Parser.MinusContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#minus.
    def exitMinus(self, ctx:MyLangV4Parser.MinusContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#mod.
    def enterMod(self, ctx:MyLangV4Parser.ModContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#mod.
    def exitMod(self, ctx:MyLangV4Parser.ModContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#string.
    def enterString(self, ctx:MyLangV4Parser.StringContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#string.
    def exitString(self, ctx:MyLangV4Parser.StringContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#lteq.
    def enterLteq(self, ctx:MyLangV4Parser.LteqContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#lteq.
    def exitLteq(self, ctx:MyLangV4Parser.LteqContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#funcallexpr.
    def enterFuncallexpr(self, ctx:MyLangV4Parser.FuncallexprContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#funcallexpr.
    def exitFuncallexpr(self, ctx:MyLangV4Parser.FuncallexprContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#lt.
    def enterLt(self, ctx:MyLangV4Parser.LtContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#lt.
    def exitLt(self, ctx:MyLangV4Parser.LtContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#incvarexpr.
    def enterIncvarexpr(self, ctx:MyLangV4Parser.IncvarexprContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#incvarexpr.
    def exitIncvarexpr(self, ctx:MyLangV4Parser.IncvarexprContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#float.
    def enterFloat(self, ctx:MyLangV4Parser.FloatContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#float.
    def exitFloat(self, ctx:MyLangV4Parser.FloatContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#posate.
    def enterPosate(self, ctx:MyLangV4Parser.PosateContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#posate.
    def exitPosate(self, ctx:MyLangV4Parser.PosateContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#and.
    def enterAnd(self, ctx:MyLangV4Parser.AndContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#and.
    def exitAnd(self, ctx:MyLangV4Parser.AndContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varincexpr.
    def enterVarincexpr(self, ctx:MyLangV4Parser.VarincexprContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varincexpr.
    def exitVarincexpr(self, ctx:MyLangV4Parser.VarincexprContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#divide.
    def enterDivide(self, ctx:MyLangV4Parser.DivideContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#divide.
    def exitDivide(self, ctx:MyLangV4Parser.DivideContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#stringucase.
    def enterStringucase(self, ctx:MyLangV4Parser.StringucaseContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#stringucase.
    def exitStringucase(self, ctx:MyLangV4Parser.StringucaseContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#exp.
    def enterExp(self, ctx:MyLangV4Parser.ExpContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#exp.
    def exitExp(self, ctx:MyLangV4Parser.ExpContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#multiply.
    def enterMultiply(self, ctx:MyLangV4Parser.MultiplyContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#multiply.
    def exitMultiply(self, ctx:MyLangV4Parser.MultiplyContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#parenexpr.
    def enterParenexpr(self, ctx:MyLangV4Parser.ParenexprContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#parenexpr.
    def exitParenexpr(self, ctx:MyLangV4Parser.ParenexprContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varcall.
    def enterVarcall(self, ctx:MyLangV4Parser.VarcallContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varcall.
    def exitVarcall(self, ctx:MyLangV4Parser.VarcallContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#or.
    def enterOr(self, ctx:MyLangV4Parser.OrContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#or.
    def exitOr(self, ctx:MyLangV4Parser.OrContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#gteq.
    def enterGteq(self, ctx:MyLangV4Parser.GteqContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#gteq.
    def exitGteq(self, ctx:MyLangV4Parser.GteqContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#gt.
    def enterGt(self, ctx:MyLangV4Parser.GtContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#gt.
    def exitGt(self, ctx:MyLangV4Parser.GtContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#int.
    def enterInt(self, ctx:MyLangV4Parser.IntContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#int.
    def exitInt(self, ctx:MyLangV4Parser.IntContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#plus.
    def enterPlus(self, ctx:MyLangV4Parser.PlusContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#plus.
    def exitPlus(self, ctx:MyLangV4Parser.PlusContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#abs.
    def enterAbs(self, ctx:MyLangV4Parser.AbsContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#abs.
    def exitAbs(self, ctx:MyLangV4Parser.AbsContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#negate.
    def enterNegate(self, ctx:MyLangV4Parser.NegateContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#negate.
    def exitNegate(self, ctx:MyLangV4Parser.NegateContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#equals.
    def enterEquals(self, ctx:MyLangV4Parser.EqualsContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#equals.
    def exitEquals(self, ctx:MyLangV4Parser.EqualsContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varPlusPlus.
    def enterVarPlusPlus(self, ctx:MyLangV4Parser.VarPlusPlusContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varPlusPlus.
    def exitVarPlusPlus(self, ctx:MyLangV4Parser.VarPlusPlusContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varPlusEquals.
    def enterVarPlusEquals(self, ctx:MyLangV4Parser.VarPlusEqualsContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varPlusEquals.
    def exitVarPlusEquals(self, ctx:MyLangV4Parser.VarPlusEqualsContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varMinusMinus.
    def enterVarMinusMinus(self, ctx:MyLangV4Parser.VarMinusMinusContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varMinusMinus.
    def exitVarMinusMinus(self, ctx:MyLangV4Parser.VarMinusMinusContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#varMinusEquals.
    def enterVarMinusEquals(self, ctx:MyLangV4Parser.VarMinusEqualsContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#varMinusEquals.
    def exitVarMinusEquals(self, ctx:MyLangV4Parser.VarMinusEqualsContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#plusPlusVar.
    def enterPlusPlusVar(self, ctx:MyLangV4Parser.PlusPlusVarContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#plusPlusVar.
    def exitPlusPlusVar(self, ctx:MyLangV4Parser.PlusPlusVarContext):
        pass


    # Enter a parse tree produced by MyLangV4Parser#minusMinusVar.
    def enterMinusMinusVar(self, ctx:MyLangV4Parser.MinusMinusVarContext):
        pass

    # Exit a parse tree produced by MyLangV4Parser#minusMinusVar.
    def exitMinusMinusVar(self, ctx:MyLangV4Parser.MinusMinusVarContext):
        pass



del MyLangV4Parser