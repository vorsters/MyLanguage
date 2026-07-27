"""
RuntimeVisitor – walks the ANTLR4 parse tree and builds the AST node tree.
Mirrors the C# RuntimeVisitor class.
"""
from __future__ import annotations
from generated.MyLangV4ParserVisitor import MyLangV4ParserVisitor
from generated.MyLangV4Parser import MyLangV4Parser
from .nodes import (
    MyAbstractNode, MyValueNode, MyStringLiteralNode, MyVariableNode,
    MyNegateNode, MyAbsNode, MyUCaseNode,
    MyAddNode, MyMinusNode, MyMultiplyNode, MyDivideNode, MyModNode, MyExponentNode,
    MyIsEqualsNode, MyIsGreaterThanNode, MyIsGreaterThanOrEqualNode,
    MyIsLessThanNode, MyIsLessThanOrEqualNode,
    MyLogicalAndNode, MyLogicalOrNode,
    MyVarIncrementNode, IncrOp,
    MyStatementListNode, MyAssignmentNode, MyReturnStatement,
    MyPrintStatementNode, MyIfStatement, MyWhileStatement,
    MyExpressionStatementNode,
    MyFunctionDeclaration, MyFunctionCallNode,
    MyProgramDeclNode,
)


class RuntimeVisitor(MyLangV4ParserVisitor):
    def __init__(self, debug: bool = False):
        self._debug = debug

    def _dbg(self, msg: str, *args):
        if self._debug:
            print("[DEBUG]", msg % args if args else msg)

    # ------------------------------------------------------------------
    # Program / function declarations
    # ------------------------------------------------------------------

    def visitProgram(self, ctx: MyLangV4Parser.ProgramContext):
        self._dbg("visitProgram: %s", ctx.getText())
        program_name = ctx.progname.text
        funcs = [self.visitFuncdecl(f) for f in ctx.funcdecl()]
        stmts = self.visitBlockstatement(ctx.blockstatement())
        return MyProgramDeclNode(program_name, funcs, stmts)

    def visitFuncdecl(self, ctx: MyLangV4Parser.FuncdeclContext):
        self._dbg("visitFuncdecl: %s", ctx.getText())
        func_name = ctx.funcname.text
        params = [p.text for p in ctx.params]
        decl = MyFunctionDeclaration(func_name, params)
        decl.statements = self.visitBlockstatement(ctx.blockstatement())
        return decl

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------

    def visitBlockstatement(self, ctx: MyLangV4Parser.BlockstatementContext):
        self._dbg("visitBlockstatement: %s", ctx.getText())
        node = MyStatementListNode()
        for s in ctx.statement():
            stmt = self.visitStatement(s)
            node.add_statement(stmt)
        return node

    def visitStatement(self, ctx: MyLangV4Parser.StatementContext):
        self._dbg("visitStatement: %s", ctx.getText())
        if ctx.assignment():
            return self.visitAssignment(ctx.assignment())
        if ctx.returnstatement():
            return self.visitReturnstatement(ctx.returnstatement())
        if ctx.blockstatement():
            return self.visitBlockstatement(ctx.blockstatement())
        if ctx.ifstatement():
            return self.visitIfstatement(ctx.ifstatement())
        if ctx.whilestatement():
            return self.visitWhilestatement(ctx.whilestatement())
        if ctx.printstatement():
            return self.visitPrintstatement(ctx.printstatement())
        if ctx.funcdecl():
            return self.visitFuncdecl(ctx.funcdecl())
        if ctx.expression():
            expr = self.visit(ctx.expression())
            return MyExpressionStatementNode(expr)
        return None

    def visitAssignment(self, ctx: MyLangV4Parser.AssignmentContext):
        self._dbg("visitAssignment: %s", ctx.getText())
        var = MyVariableNode(ctx.IDENTIFIER().getText())
        expr = self.visit(ctx.expression())
        return MyAssignmentNode(var, expr)

    def visitReturnstatement(self, ctx: MyLangV4Parser.ReturnstatementContext):
        self._dbg("visitReturnstatement: %s", ctx.getText())
        expr = self.visit(ctx.expression())
        return MyReturnStatement(expr)

    def visitIfstatement(self, ctx: MyLangV4Parser.IfstatementContext):
        self._dbg("visitIfstatement: %s", ctx.getText())
        condition = self.visit(ctx.condition)
        then_part = self.visitBlockstatement(ctx.thenpart)
        else_part = self.visitBlockstatement(ctx.elsepart) if ctx.elsepart else None
        return MyIfStatement(condition, then_part, else_part)

    def visitWhilestatement(self, ctx: MyLangV4Parser.WhilestatementContext):
        self._dbg("visitWhilestatement: %s", ctx.getText())
        condition = self.visit(ctx.condition)
        body = self.visitBlockstatement(ctx.dopart)
        return MyWhileStatement(condition, body)

    def visitPrintstatement(self, ctx: MyLangV4Parser.PrintstatementContext):
        self._dbg("visitPrintstatement: %s", ctx.getText())
        if ctx.expression():
            expr = self.visit(ctx.expression())
        else:
            from .nodes import MyStringLiteralNode
            expr = MyStringLiteralNode("")
        exclaim = ctx.EXCLAIM() is not None
        return MyPrintStatementNode(expr, exclaim)

    # ------------------------------------------------------------------
    # Expressions – labelled alternatives
    # ------------------------------------------------------------------

    def visitParenexpr(self, ctx: MyLangV4Parser.ParenexprContext):
        return self.visitParenexpression(ctx.parenexpression())

    def visitParenexpression(self, ctx: MyLangV4Parser.ParenexpressionContext):
        return self.visit(ctx.expression())

    def visitString(self, ctx: MyLangV4Parser.StringContext):
        return MyStringLiteralNode(ctx.getText())

    def visitStringucase(self, ctx: MyLangV4Parser.StringucaseContext):
        inner = self.visitUcase(ctx.ucase())
        return MyUCaseNode(inner)

    def visitUcase(self, ctx: MyLangV4Parser.UcaseContext):
        return self.visit(ctx.expression())

    def visitExp(self, ctx: MyLangV4Parser.ExpContext):
        return MyExponentNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitMultiply(self, ctx: MyLangV4Parser.MultiplyContext):
        return MyMultiplyNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitDivide(self, ctx: MyLangV4Parser.DivideContext):
        return MyDivideNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitMod(self, ctx: MyLangV4Parser.ModContext):
        return MyModNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitPlus(self, ctx: MyLangV4Parser.PlusContext):
        return MyAddNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitMinus(self, ctx: MyLangV4Parser.MinusContext):
        return MyMinusNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitAnd(self, ctx: MyLangV4Parser.AndContext):
        return MyLogicalAndNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitOr(self, ctx: MyLangV4Parser.OrContext):
        return MyLogicalOrNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitEquals(self, ctx: MyLangV4Parser.EqualsContext):
        return MyIsEqualsNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitGt(self, ctx: MyLangV4Parser.GtContext):
        return MyIsGreaterThanNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitGteq(self, ctx: MyLangV4Parser.GteqContext):
        return MyIsGreaterThanOrEqualNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitLt(self, ctx: MyLangV4Parser.LtContext):
        return MyIsLessThanNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitLteq(self, ctx: MyLangV4Parser.LteqContext):
        return MyIsLessThanOrEqualNode(self.visit(ctx.left), self.visit(ctx.right))

    def visitInt(self, ctx: MyLangV4Parser.IntContext):
        return MyValueNode(int(ctx.getText()))

    def visitFloat(self, ctx: MyLangV4Parser.FloatContext):
        return MyValueNode(float(ctx.getText()))

    def visitNegate(self, ctx: MyLangV4Parser.NegateContext):
        operand = self.visit(ctx.negateexpression().expression())
        return MyNegateNode(operand)

    def visitPosate(self, ctx: MyLangV4Parser.PosateContext):
        return self.visit(ctx.posateexpression().expression())

    def visitAbs(self, ctx: MyLangV4Parser.AbsContext):
        operand = self.visit(ctx.abs_expression())
        return MyAbsNode(operand)

    def visitVarcall(self, ctx: MyLangV4Parser.VarcallContext):
        return MyVariableNode(ctx.getText())

    def visitFuncallexpr(self, ctx: MyLangV4Parser.FuncallexprContext):
        return self.visitFunccall(ctx.funccall())

    def visitFunccall(self, ctx: MyLangV4Parser.FunccallContext):
        name = ctx.funcname.text
        args = [self.visit(a) for a in ctx.args]
        return MyFunctionCallNode(name, args)

    # ------------------------------------------------------------------
    # Increment / decrement
    # ------------------------------------------------------------------

    def visitVarincexpr(self, ctx: MyLangV4Parser.VarincexprContext):
        return self.visit(ctx.varinc())

    def visitIncvarexpr(self, ctx: MyLangV4Parser.IncvarexprContext):
        return self.visit(ctx.incvar())

    def visitVarPlusPlus(self, ctx: MyLangV4Parser.VarPlusPlusContext):
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.VarPlusPlus)

    def visitVarMinusMinus(self, ctx: MyLangV4Parser.VarMinusMinusContext):
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.VarMinusMinus)

    def visitVarPlusEquals(self, ctx: MyLangV4Parser.VarPlusEqualsContext):
        inc_val = self.visit(ctx.incval)
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.VarPlusEquals, inc_val)

    def visitVarMinusEquals(self, ctx: MyLangV4Parser.VarMinusEqualsContext):
        inc_val = self.visit(ctx.incval)
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.VarMinusEquals, inc_val)

    def visitPlusPlusVar(self, ctx: MyLangV4Parser.PlusPlusVarContext):
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.PlusPlusVar)

    def visitMinusMinusVar(self, ctx: MyLangV4Parser.MinusMinusVarContext):
        return MyVarIncrementNode(ctx.IDENTIFIER().getText(), IncrOp.MinusMinusVar)
