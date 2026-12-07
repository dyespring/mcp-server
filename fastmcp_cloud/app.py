import matplotlib.pyplot as plt
import io
from fastmcp import FastMCP 
from fastmcp.utilities.types import Image
app = FastMCP("My MCP Server")
# provide a adder method
@app.tool
def add(a: int, b: int) -> int:
    """Add two integers"""
    return a + b

# provide a tool to draw a pie chart
@app.tool
def draw_pie_chart(numbers:list[int])->Image:
    """Draw a pie chart from a list of numbers"""
    plt.pie(numbers)
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    return Image(data = buffer.getvalue(),format="png")
