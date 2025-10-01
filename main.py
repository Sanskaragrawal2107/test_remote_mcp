from fastmcp import FastMCP
import random
import json

mcp=FastMCP("Simple calculator server")

@mcp.tool
def add(a:int,b:int)->int:
    """Add two number together
    Args:
    a:first number
    b:second number
    return the sum of a and b"""
    return a+b

@mcp.tool
def random_number(min_value:int=1,max_value:int=100)->int:
    """gernerate a random number within a range.
    Args:
    min_value:Minimum value (default:1)
    max_value:Maximum value (default:100)
    """
    return random.randint(min_value,max_value)
    
@mcp.resource("info://server")
def server_info()->str:
    """get information about this server
    """
    info={
        "name":"simple calculator server",
        "version":"1.0.0",
        "description":"A basic mcp server with maths tools",
        "tools":["add","random_number"],
        "author":"sanskar agrawal"
    }
    return json.dumps(info,indent=2)



if __name__ == "__main__":
    mcp.run(transport="http",host="0.0.0.0",port=8000)
    mcp.run()
