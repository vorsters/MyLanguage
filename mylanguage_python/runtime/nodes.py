"""
MyLanguage AST nodes – Python port of the C# MyLanguageRuntime.
Each node implements evaluate(context) -> value and list(context) -> str.
"""
from __future__ import annotations
import math
import sys
from typing import List, Optional, Any

try:
    import colorama
    colorama.init(autoreset=True)
    _COLORAMA_AVAILABLE = True
except ImportError:
    _COLORAMA_AVAILABLE = False


def _color_output_enabled() -> bool:
    """Only emit ANSI color codes to a real terminal (not when piped/captured)."""
    return _COLORAMA_AVAILABLE and sys.stdout.isatty()


# ---------------------------------------------------------------------------
# Base
# ---------------------------------------------------------------------------

class MyAbstractNode:
    def evaluate(self, context: "MyContext") -> Any:
        raise NotImplementedError(f"{type(self).__name__}.evaluate")

    def list(self, context: "MyContext") -> None:
        pass


# ---------------------------------------------------------------------------
# Terminal / value nodes
# ---------------------------------------------------------------------------

class MyValueNode(MyAbstractNode):
    """Holds an int or float literal."""
    def __init__(self, value):
        self.value = value

    def evaluate(self, context):
        return self.value

    def list(self, context):
        context.list_log.append(str(self.value))


class MyStringLiteralNode(MyAbstractNode):
    """Holds a string literal (including surrounding quotes from source)."""
    def __init__(self, raw: str):
        # strip surrounding quotes if present
        self.value = raw[1:-1] if (len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"') else raw

    def evaluate(self, context):
        return self.value

    def list(self, context):
        context.list_log.append(f'"{self.value}"')


class MyVariableNode(MyAbstractNode):
    def __init__(self, name: str):
        self.name = name

    def evaluate(self, context):
        return context.get_variable(self.name)

    def list(self, context):
        context.list_log.append(self.name)


# ---------------------------------------------------------------------------
# Unary nodes
# ---------------------------------------------------------------------------

class MyNegateNode(MyAbstractNode):
    def __init__(self, operand: MyAbstractNode):
        self.operand = operand

    def evaluate(self, context):
        return -self.operand.evaluate(context)

    def list(self, context):
        context.list_log.append("-")
        self.operand.list(context)


class MyAbsNode(MyAbstractNode):
    def __init__(self, operand: MyAbstractNode):
        self.operand = operand

    def evaluate(self, context):
        return abs(self.operand.evaluate(context))

    def list(self, context):
        context.list_log.append("`")
        self.operand.list(context)


class MyUCaseNode(MyAbstractNode):
    def __init__(self, operand: MyAbstractNode):
        self.operand = operand

    def evaluate(self, context):
        val = self.operand.evaluate(context)
        return str(val).upper()

    def list(self, context):
        context.list_log.append("^")
        self.operand.list(context)


# ---------------------------------------------------------------------------
# Binary arithmetic nodes
# ---------------------------------------------------------------------------

class MyBinaryOpNode(MyAbstractNode):
    def __init__(self, left: MyAbstractNode, right: MyAbstractNode):
        self.left = left
        self.right = right

    def _eval_both(self, context):
        return self.left.evaluate(context), self.right.evaluate(context)


class MyAddNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        # support string concatenation
        if isinstance(l, str) or isinstance(r, str):
            return str(l) + str(r)
        return l + r

    def list(self, context):
        self.left.list(context); context.list_log.append(" + "); self.right.list(context)


class MyMinusNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return l - r

    def list(self, context):
        self.left.list(context); context.list_log.append(" - "); self.right.list(context)


class MyMultiplyNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return l * r

    def list(self, context):
        self.left.list(context); context.list_log.append(" * "); self.right.list(context)


class MyDivideNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        if r == 0:
            raise ZeroDivisionError("MyLanguage: division by zero")
        result = l / r
        # return int if both operands were ints and result is whole
        if isinstance(l, int) and isinstance(r, int) and result == int(result):
            return int(result)
        return result

    def list(self, context):
        self.left.list(context); context.list_log.append(" / "); self.right.list(context)


class MyModNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return l % r

    def list(self, context):
        self.left.list(context); context.list_log.append(" % "); self.right.list(context)


class MyExponentNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return l ** r

    def list(self, context):
        self.left.list(context); context.list_log.append(" ^ "); self.right.list(context)


# ---------------------------------------------------------------------------
# Comparison nodes
# ---------------------------------------------------------------------------

class MyIsEqualsNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if l == r else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" == "); self.right.list(context)


class MyIsGreaterThanNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if l > r else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" > "); self.right.list(context)


class MyIsGreaterThanOrEqualNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if l >= r else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" >= "); self.right.list(context)


class MyIsLessThanNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if l < r else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" < "); self.right.list(context)


class MyIsLessThanOrEqualNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if l <= r else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" <= "); self.right.list(context)


# ---------------------------------------------------------------------------
# Logical nodes
# ---------------------------------------------------------------------------

class MyLogicalAndNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if (l and r) else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" AND "); self.right.list(context)


class MyLogicalOrNode(MyBinaryOpNode):
    def evaluate(self, context):
        l, r = self._eval_both(context)
        return 1 if (l or r) else 0

    def list(self, context):
        self.left.list(context); context.list_log.append(" OR "); self.right.list(context)


# ---------------------------------------------------------------------------
# Variable increment nodes  (i++, i--, i+=val, i-=val, ++i, --i)
# ---------------------------------------------------------------------------

class IncrOp:
    VarPlusPlus = "i++"
    VarMinusMinus = "i--"
    VarPlusEquals = "i+="
    VarMinusEquals = "i-="
    PlusPlusVar = "++i"
    MinusMinusVar = "--i"


class MyVarIncrementNode(MyAbstractNode):
    def __init__(self, var_name: str, op: str, inc_val: Optional[MyAbstractNode] = None):
        self.var_name = var_name
        self.op = op
        self.inc_val = inc_val

    def evaluate(self, context):
        current = context.get_variable(self.var_name)
        if self.op == IncrOp.VarPlusPlus:
            old = current
            context.set_variable(self.var_name, current + 1)
            return old
        elif self.op == IncrOp.VarMinusMinus:
            old = current
            context.set_variable(self.var_name, current - 1)
            return old
        elif self.op == IncrOp.PlusPlusVar:
            context.set_variable(self.var_name, current + 1)
            return current + 1
        elif self.op == IncrOp.MinusMinusVar:
            context.set_variable(self.var_name, current - 1)
            return current - 1
        elif self.op == IncrOp.VarPlusEquals:
            val = self.inc_val.evaluate(context)
            context.set_variable(self.var_name, current + val)
            return current + val
        elif self.op == IncrOp.VarMinusEquals:
            val = self.inc_val.evaluate(context)
            context.set_variable(self.var_name, current - val)
            return current - val
        raise ValueError(f"Unknown increment op: {self.op}")

    def list(self, context):
        context.list_log.append(f"{self.var_name} {self.op}")


# ---------------------------------------------------------------------------
# Statement nodes
# ---------------------------------------------------------------------------

class MyStatementNode(MyAbstractNode):
    pass


class MyStatementListNode(MyStatementNode):
    def __init__(self):
        self.statements: List[MyStatementNode] = []

    def add_statement(self, stmt: Optional[MyStatementNode]):
        if stmt is not None:
            self.statements.append(stmt)

    def evaluate(self, context):
        result = None
        for stmt in self.statements:
            result = stmt.evaluate(context)
            if context.returned:
                break
        return result

    def list(self, context):
        context.list_log.append("{")
        context.list_log.indent += 1
        for stmt in self.statements:
            context.list_log.append("\n" + "  " * context.list_log.indent)
            stmt.list(context)
        context.list_log.indent -= 1
        context.list_log.append("\n" + "  " * context.list_log.indent + "}")


class MyAssignmentNode(MyStatementNode):
    def __init__(self, var: MyVariableNode, expr: MyAbstractNode):
        self.var = var
        self.expr = expr

    def evaluate(self, context):
        val = self.expr.evaluate(context)
        context.set_variable(self.var.name, val)
        return val

    def list(self, context):
        self.var.list(context)
        context.list_log.append(" := ")
        self.expr.list(context)
        context.list_log.append(";")


class MyReturnStatement(MyStatementNode):
    def __init__(self, expr: MyAbstractNode):
        self.expr = expr

    def evaluate(self, context):
        val = self.expr.evaluate(context)
        context.return_value = val
        context.returned = True
        return val

    def list(self, context):
        context.list_log.append("return ")
        self.expr.list(context)
        context.list_log.append(";")


class MyPrintStatementNode(MyStatementNode):
    def __init__(self, expr: MyAbstractNode, exclaim: bool = False):
        self.expr = expr
        self.exclaim = exclaim

    def evaluate(self, context):
        val = self.expr.evaluate(context)
        output = str(val)
        if _color_output_enabled():
            style = colorama.Fore.BLUE
            if self.exclaim:
                style += colorama.Back.WHITE
            print(f"{style}{output}")
        else:
            print(output)
        context.add_log(output + "\n")
        return val

    def list(self, context):
        context.list_log.append("print")
        if self.exclaim:
            context.list_log.append("!")
        context.list_log.append(" ")
        self.expr.list(context)
        context.list_log.append(";")


class MyIfStatement(MyStatementNode):
    def __init__(self, condition: MyAbstractNode,
                 then_part: MyStatementListNode,
                 else_part: Optional[MyStatementListNode] = None):
        self.condition = condition
        self.then_part = then_part
        self.else_part = else_part

    def evaluate(self, context):
        cond = self.condition.evaluate(context)
        if cond:
            return self.then_part.evaluate(context)
        elif self.else_part is not None:
            return self.else_part.evaluate(context)
        return None

    def list(self, context):
        context.list_log.append("if (")
        self.condition.list(context)
        context.list_log.append(") then")
        self.then_part.list(context)
        if self.else_part:
            context.list_log.append(" else ")
            self.else_part.list(context)


class MyWhileStatement(MyStatementNode):
    def __init__(self, condition: MyAbstractNode, body: MyStatementListNode):
        self.condition = condition
        self.body = body

    def evaluate(self, context):
        result = None
        while self.condition.evaluate(context) and not context.returned:
            result = self.body.evaluate(context)
        return result

    def list(self, context):
        context.list_log.append("while (")
        self.condition.list(context)
        context.list_log.append(")")
        self.body.list(context)


class MyExpressionStatementNode(MyStatementNode):
    """Wraps a bare expression used as a statement."""
    def __init__(self, expr: MyAbstractNode):
        self.expr = expr

    def evaluate(self, context):
        return self.expr.evaluate(context)

    def list(self, context):
        self.expr.list(context)
        context.list_log.append(";")


# ---------------------------------------------------------------------------
# Function nodes
# ---------------------------------------------------------------------------

class MyFunctionDeclaration(MyStatementNode):
    def __init__(self, name: str, params: List[str]):
        self.name = name
        self.params = params
        self.statements: Optional[MyStatementListNode] = None

    def evaluate(self, context):
        context.add_function(self.name, self)
        return 0

    def list(self, context):
        params_str = ", ".join(self.params)
        context.list_log.append(f"declare function: {self.name}({params_str})")
        if self.statements:
            self.statements.list(context)


class MyFunctionCallNode(MyAbstractNode):
    def __init__(self, name: str, args: List[MyAbstractNode]):
        self.name = name
        self.args = args

    def evaluate(self, context):
        func = context.get_function(self.name)

        child_ctx = context.create_child()

        for i, param in enumerate(func.params):
            val = self.args[i].evaluate(context)
            child_ctx.set_variable(param, val)

        func.statements.evaluate(child_ctx)
        return child_ctx.return_value

    def list(self, context):
        args_parts = []
        context.list_log.append(f"call {self.name}(")
        for i, arg in enumerate(self.args):
            arg.list(context)
            if i < len(self.args) - 1:
                context.list_log.append(", ")
        context.list_log.append(")")


# ---------------------------------------------------------------------------
# Program nodes
# ---------------------------------------------------------------------------

class MyProgramDeclNode(MyAbstractNode):
    def __init__(self, name: str, funcs: List[MyFunctionDeclaration],
                 statements: MyStatementListNode):
        self.name = name
        self.funcs = funcs
        self.statements = statements

    def evaluate(self, context):
        context.add_program(self.name, self)
        return 0

    def run(self, context):
        """Execute this program in a fresh child context."""
        ctx = context.create_child()
        for func in self.funcs:
            func.evaluate(ctx)
        self.statements.evaluate(ctx)
        return ctx
