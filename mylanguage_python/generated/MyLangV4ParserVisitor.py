# Generated from grammar/MyLangV4Parser.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .MyLangV4Parser import MyLangV4Parser
else:
    from MyLangV4Parser import MyLangV4Parser

# This class defines a complete generic visitor for a parse tree produced by MyLangV4Parser.

class MyLangV4ParserVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by MyLangV4Parser#runprogram.
    def visitRunprogram(self, ctx:MyLangV4Parser.RunprogramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#program.
    def visitProgram(self, ctx:MyLangV4Parser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#assignment.
    def visitAssignment(self, ctx:MyLangV4Parser.AssignmentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#returnstatement.
    def visitReturnstatement(self, ctx:MyLangV4Parser.ReturnstatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#blockstatement.
    def visitBlockstatement(self, ctx:MyLangV4Parser.BlockstatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#ifstatement.
    def visitIfstatement(self, ctx:MyLangV4Parser.IfstatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#whilestatement.
    def visitWhilestatement(self, ctx:MyLangV4Parser.WhilestatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#printstatement.
    def visitPrintstatement(self, ctx:MyLangV4Parser.PrintstatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#statement.
    def visitStatement(self, ctx:MyLangV4Parser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#funcdecl.
    def visitFuncdecl(self, ctx:MyLangV4Parser.FuncdeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#funccall.
    def visitFunccall(self, ctx:MyLangV4Parser.FunccallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#parenexpression.
    def visitParenexpression(self, ctx:MyLangV4Parser.ParenexpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#negateexpression.
    def visitNegateexpression(self, ctx:MyLangV4Parser.NegateexpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#posateexpression.
    def visitPosateexpression(self, ctx:MyLangV4Parser.PosateexpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#abs_expression.
    def visitAbs_expression(self, ctx:MyLangV4Parser.Abs_expressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#ucase.
    def visitUcase(self, ctx:MyLangV4Parser.UcaseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#minus.
    def visitMinus(self, ctx:MyLangV4Parser.MinusContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#mod.
    def visitMod(self, ctx:MyLangV4Parser.ModContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#string.
    def visitString(self, ctx:MyLangV4Parser.StringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#lteq.
    def visitLteq(self, ctx:MyLangV4Parser.LteqContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#funcallexpr.
    def visitFuncallexpr(self, ctx:MyLangV4Parser.FuncallexprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#lt.
    def visitLt(self, ctx:MyLangV4Parser.LtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#incvarexpr.
    def visitIncvarexpr(self, ctx:MyLangV4Parser.IncvarexprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#float.
    def visitFloat(self, ctx:MyLangV4Parser.FloatContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#posate.
    def visitPosate(self, ctx:MyLangV4Parser.PosateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#and.
    def visitAnd(self, ctx:MyLangV4Parser.AndContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varincexpr.
    def visitVarincexpr(self, ctx:MyLangV4Parser.VarincexprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#divide.
    def visitDivide(self, ctx:MyLangV4Parser.DivideContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#stringucase.
    def visitStringucase(self, ctx:MyLangV4Parser.StringucaseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#exp.
    def visitExp(self, ctx:MyLangV4Parser.ExpContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#multiply.
    def visitMultiply(self, ctx:MyLangV4Parser.MultiplyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#parenexpr.
    def visitParenexpr(self, ctx:MyLangV4Parser.ParenexprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varcall.
    def visitVarcall(self, ctx:MyLangV4Parser.VarcallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#or.
    def visitOr(self, ctx:MyLangV4Parser.OrContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#gteq.
    def visitGteq(self, ctx:MyLangV4Parser.GteqContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#gt.
    def visitGt(self, ctx:MyLangV4Parser.GtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#int.
    def visitInt(self, ctx:MyLangV4Parser.IntContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#plus.
    def visitPlus(self, ctx:MyLangV4Parser.PlusContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#abs.
    def visitAbs(self, ctx:MyLangV4Parser.AbsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#negate.
    def visitNegate(self, ctx:MyLangV4Parser.NegateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#equals.
    def visitEquals(self, ctx:MyLangV4Parser.EqualsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varPlusPlus.
    def visitVarPlusPlus(self, ctx:MyLangV4Parser.VarPlusPlusContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varPlusEquals.
    def visitVarPlusEquals(self, ctx:MyLangV4Parser.VarPlusEqualsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varMinusMinus.
    def visitVarMinusMinus(self, ctx:MyLangV4Parser.VarMinusMinusContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#varMinusEquals.
    def visitVarMinusEquals(self, ctx:MyLangV4Parser.VarMinusEqualsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#plusPlusVar.
    def visitPlusPlusVar(self, ctx:MyLangV4Parser.PlusPlusVarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by MyLangV4Parser#minusMinusVar.
    def visitMinusMinusVar(self, ctx:MyLangV4Parser.MinusMinusVarContext):
        return self.visitChildren(ctx)



del MyLangV4Parser