"""A deliberately small, deterministic tool exposed to the model."""
import ast
from decimal import Decimal, localcontext, ROUND_HALF_UP, DecimalException


class CalculationError(ValueError):
    pass


def calculate(expression: str) -> str:
    if not isinstance(expression, str) or not expression or len(expression) > 256:
        raise CalculationError("Expression must contain 1..256 characters")
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except (SyntaxError, RecursionError) as exc:
        raise CalculationError("Invalid expression") from exc
    if sum(1 for _ in ast.walk(tree)) > 64:
        raise CalculationError("Expression too complex")
    source = expression.strip()

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            # Parse original decimal spelling, never a binary float conversion.
            literal = ast.get_source_segment(source, node)
            value = Decimal(literal)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand)
            value = -value if isinstance(node.op, ast.USub) else value
        elif isinstance(node, ast.BinOp):
            left, right = visit(node.left), visit(node.right)
            if isinstance(node.op, ast.Add):
                value = left + right
            elif isinstance(node.op, ast.Sub):
                value = left - right
            elif isinstance(node.op, ast.Mult):
                value = left * right
            elif isinstance(node.op, ast.Div):
                value = left / right
            else:
                raise CalculationError("Only +, -, *, / are supported")
        else:
            raise CalculationError("Only decimal numbers and arithmetic are allowed")
        if not value.is_finite() or abs(value) > Decimal("1e20"):
            raise CalculationError("Result outside supported range")
        return value

    try:
        with localcontext() as ctx:
            ctx.prec = 50
            answer = visit(tree.body).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            return format(answer, ".2f")
    except (DecimalException, ValueError, OverflowError) as exc:
        raise CalculationError(str(exc)) from exc
