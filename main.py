from fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("calculator")


# -----------------------------
# Addition
# -----------------------------
@mcp.tool()
def add(a: float, b: float):
    """
    Add two numbers.
    """
    return {"result": a + b}


# -----------------------------
# Subtraction
# -----------------------------
@mcp.tool()
def subtract(a: float, b: float):
    """
    Subtract second number from first.
    """
    return {"result": a - b}


# -----------------------------
# Multiplication
# -----------------------------
@mcp.tool()
def multiply(a: float, b: float):
    """
    Multiply two numbers.
    """
    return {"result": a * b}


# -----------------------------
# Division
# -----------------------------
@mcp.tool()
def divide(a: float, b: float):
    """
    Divide first number by second.
    """

    if b == 0:
        return {"error": "Division by zero is not allowed"}

    return {"result": a / b}


# -----------------------------
# Power
# -----------------------------
@mcp.tool()
def power(base: float, exponent: float):
    """
    Calculate base raised to exponent.
    """
    return {"result": base ** exponent}


# -----------------------------
# Modulo
# -----------------------------
@mcp.tool()
def modulo(a: float, b: float):
    """
    Return remainder of division.
    """
    return {"result": a % b}

# -------------------------------------------------
# Resource: Server Information
# -------------------------------------------------
import json

@mcp.resource("calculator://info")
def server_info():
    return json.dumps({
        "name": "Calculator MCP Server",
        "version": "1.0.0",
        "description": "A simple MCP server that provides calculator tools.",
        "author": "Utkarsh Pise"
    }, indent=2)

# -----------------------------
# Run MCP Server
# -----------------------------
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)