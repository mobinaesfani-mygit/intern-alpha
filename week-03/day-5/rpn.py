def evaluate_rpn(expr: str) -> float:
    """
    Evaluate a Postfix (RPN) expression using a stack.

    Time Complexity: O(n)
    Space Complexity: O(n)

    Args:
        expr: A space-separated Postfix expression.

    Returns:
        The result of the expression as a float.

    Raises:
        ValueError: If the expression is invalid or division by zero occurs.
    """
    stack = []
    operators = {"+", "-", "*", "/"}

    tokens = expr.split()

    for token in tokens:

        if token in operators:
            if len(stack) < 2:
                raise ValueError("not enough operands")

            right = stack.pop()
            left = stack.pop()

            if token == "+":
                result = left + right

            elif token == "-":
                result = left - right

            elif token == "*":
                result = left * right

            else:
                if right == 0:
                    raise ValueError("division by zero")
                result = left / right

            stack.append(result)

        else:
            try:
                number = float(token)
                stack.append(number)
            except ValueError:
                raise ValueError(f"unknown token: {token}")

    if len(stack) < 1:
        raise ValueError("not enough operands")

    if len(stack) > 1:
        raise ValueError("too many operands")

    return stack[0]