import ast
import math
import operator
from datetime import datetime


PROJECT_TITLE = "OpenAI Rule-Based Tool Agent"

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate_node(node: ast.AST) -> int | float:
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise ValueError
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY_OPERATORS:
        operation = _BINARY_OPERATORS[type(node.op)]
        return operation(_evaluate_node(node.left), _evaluate_node(node.right))

    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY_OPERATORS:
        operation = _UNARY_OPERATORS[type(node.op)]
        return operation(_evaluate_node(node.operand))

    raise ValueError


def calculator(expression: str) -> str:
    """Evaluate numbers, parentheses, and the +, -, *, and / operators."""
    if not expression.strip() or len(expression) > 200:
        return "Invalid calculator expression."

    try:
        parsed = ast.parse(expression, mode="eval")
        if sum(1 for _ in ast.walk(parsed)) > 50:
            return "Invalid calculator expression."

        result = _evaluate_node(parsed.body)
        if isinstance(result, float) and not math.isfinite(result):
            return "Invalid calculator expression."
        return str(result)
    except ZeroDivisionError:
        return "Calculator error: division by zero."
    except (SyntaxError, TypeError, ValueError, OverflowError):
        return "Invalid calculator expression."


def get_current_time() -> str:
    """Return current local date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_project_info() -> str:
    """Return basic project information."""
    return (
        f"{PROJECT_TITLE} is a small chat agent that uses explicit rules for "
        "calculator, time, and project-info tools, with an OpenAI LLM fallback."
    )
