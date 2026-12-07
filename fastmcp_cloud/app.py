from fastmcp import FastMCP 
app = FastMCP("My MCP Server")
# provide a adder method
@app.tool
def add(a: int, b: int) -> int:
    """Add two integers"""
    return a + b