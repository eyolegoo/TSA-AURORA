import ast
import math
import operator
import os

import redis
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
db = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    decode_responses=True,
    socket_connect_timeout=2,
)

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: math.pow,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
CONSTANTS = {"pi": math.pi, "e": math.e}


def factorial(x):
    if x < 0 or x > 170 or x != int(x):
        raise ValueError("factorial needs a whole number from 0 to 170")
    return float(math.factorial(int(x)))


def get_functions(degrees):
    to_radians = math.radians if degrees else float
    from_radians = math.degrees if degrees else float

    def sin(x):
        return round(math.sin(to_radians(x)), 15)

    def cos(x):
        return round(math.cos(to_radians(x)), 15)

    return {
        "sin": sin,
        "cos": cos,
        "tan": lambda x: sin(x) / cos(x),
        "asin": lambda x: from_radians(math.asin(x)),
        "acos": lambda x: from_radians(math.acos(x)),
        "atan": lambda x: from_radians(math.atan(x)),
        "sqrt": math.sqrt,
        "log": math.log10,
        "ln": math.log,
        "abs": abs,
        "fact": factorial,
    }


def evaluate(node, functions):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return float(node.value)
    if isinstance(node, ast.Name) and node.id in CONSTANTS:
        return CONSTANTS[node.id]
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = evaluate(node.left, functions)
        right = evaluate(node.right, functions)
        return OPERATORS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate(node.operand, functions))
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id in functions
        and len(node.args) == 1
        and not node.keywords
    ):
        return functions[node.func.id](evaluate(node.args[0], functions))
    raise ValueError("unsupported input")


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/calculate")
def calculate():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Invalid request"), 400
    expression = str(data.get("expression", ""))
    if len(expression) > 200 or "#" in expression:
        return jsonify(error="Invalid expression"), 400
    try:
        tree = ast.parse(expression.replace("^", "**"), mode="eval")
        functions = get_functions(data.get("degrees", True))
        value = evaluate(tree.body, functions)
        if not math.isfinite(value):
            raise OverflowError
    except ZeroDivisionError:
        return jsonify(error="Undefined: division by zero"), 400
    except OverflowError:
        return jsonify(error="Number is too large"), 400
    except (ValueError, SyntaxError, TypeError, RecursionError):
        return jsonify(error="Invalid expression"), 400
    result = format(value + 0.0, ".12g")
    try:
        db.lpush("history", f"{expression} = {result}")
        db.ltrim("history", 0, 19)
    except redis.RedisError:
        app.logger.warning("Could not save history")
    return jsonify(result=result)


@app.get("/history")
def history():
    try:
        return jsonify(db.lrange("history", 0, 19))
    except redis.RedisError:
        return jsonify(error="History is unavailable"), 503


@app.delete("/history")
def clear_history():
    try:
        db.delete("history")
    except redis.RedisError:
        return jsonify(error="History is unavailable"), 503
    return jsonify(cleared=True)


if __name__ == "__main__":
    app.run(port=5000)
