# arith_server.property
from __future__ import annotations
from fastmcp import FastMCP

mcp = FastMCP("arith")

def _as_number(x):
    # Accept ints/floats or numeric strings; raise cleean errors otherwise
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        return float(x.strip())
    raise TypeError("Expected a number (int/float or numeric string)")

@mcp.tool()
async def add(a: float, b: float) -> float:
    """Return a + b """
    return _as_number(a) + _as_number(b)

@mcp.tool()
async def subtract(a: float, b: float) -> float:
    """Return a - b """
    return _as_number(a) - _as_number(b)

@mcp.tool()
async def multiply(a: float, b: float) -> float:
    """Return a * b """
    return _as_number(a) * _as_number(b)

@mcp.tool()
async def divide(a: float, b: float) -> float:
    """Return a / b """
    b_val = _as_number(b)
    if b_val == 0:
        raise ValueError("Cannot divide by zero")
    return _as_number(a) / b_val

@mcp.tool()
async def power(a: float, b: float) -> float:
    """Return a ** b """
    return _as_number(a) ** _as_number(b)

@mcp.tool()
async def square_root(a: float) -> float:
    """Return the square root of a """
    val = _as_number(a)
    if val < 0:
        raise ValueError("Cannot compute square root of a negative number")
    return val ** 0.5

@mcp.tool()
async def modulus(a: float, b: float) -> float:
    """Return a % b. Raises on modulus by zero"""
    a = _as_number(a)
    b = _as_number(b)
    if b == 0:
        raise ZeroDivisionError("Modulus by zero")
    return a % b




def main():
    mcp.run()


if __name__ == "__main__":
    main()
