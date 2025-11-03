print(1*9*3)
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode  # Preferred way to handle tool execution
# Yes I am giving the next first branch pdfirst
graph = StateGraph()

