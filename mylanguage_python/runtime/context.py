"""
MyContext – execution context for MyLanguage programs.
"""
from __future__ import annotations
from typing import Any, Dict, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .nodes import MyFunctionDeclaration, MyProgramDeclNode


class ListLog:
    def __init__(self):
        self._parts = []
        self.indent = 0

    def append(self, text: str):
        self._parts.append(text)

    def __str__(self):
        return "".join(self._parts)


class MyContext:
    def __init__(self):
        self.variables: Dict[str, Any] = {}
        self.functions: Dict[str, "MyFunctionDeclaration"] = {}
        self.programs: Dict[str, "MyProgramDeclNode"] = {}
        self.return_value: Any = None
        self.returned: bool = False
        self._log: list = []
        self.list_log = ListLog()

    # ------------------------------------------------------------------
    # Variables
    # ------------------------------------------------------------------

    def set_variable(self, name: str, value: Any):
        self.variables[name] = value

    def get_variable(self, name: str) -> Any:
        if name not in self.variables:
            raise NameError(f"MyLanguage: undefined variable '{name}'")
        return self.variables[name]

    # ------------------------------------------------------------------
    # Functions
    # ------------------------------------------------------------------

    def add_function(self, name: str, func: "MyFunctionDeclaration"):
        self.functions[name] = func

    def get_function(self, name: str) -> "MyFunctionDeclaration":
        if name not in self.functions:
            raise NameError(f"MyLanguage: undefined function '{name}'")
        return self.functions[name]

    # ------------------------------------------------------------------
    # Programs
    # ------------------------------------------------------------------

    def add_program(self, name: str, program: "MyProgramDeclNode"):
        self.programs[name] = program

    def get_program(self, name: str) -> "MyProgramDeclNode":
        if name not in self.programs:
            raise NameError(f"MyLanguage: undefined program '{name}'")
        return self.programs[name]

    # ------------------------------------------------------------------
    # Logging
    # ------------------------------------------------------------------

    def add_log(self, text: str):
        self._log.append(text)

    def get_log(self) -> str:
        return "".join(self._log)

    # ------------------------------------------------------------------
    # Child context (for function calls)
    # ------------------------------------------------------------------

    def create_child(self) -> "MyContext":
        child = MyContext()
        child.functions = self.functions   # share function table
        child.programs = self.programs     # share program table
        return child
