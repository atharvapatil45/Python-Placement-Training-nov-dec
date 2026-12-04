from .basic import add, subtract
from .advance import multiply, divide


def calculate(a, b, operation):
    op = operation.strip().lower()

    if op in ("add", "+"):
        return add(a, b)
    elif op in ("subtract", "sub", "-"):
        return subtract(a, b)
    elif op in ("multiply", "mul", "*"):
        return multiply(a, b)
    elif op in ("divide", "div", "/"):
        return divide(a, b)
    else:
        raise ValueError(f"Unsupported operation: {operation}")