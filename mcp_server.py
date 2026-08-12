from fastmcp import FastMCP

mcp = FastMCP(name= 'Travel Agent')

@mcp.tool()
def get_weather():
    """Get the weather for a specific city"""
    return {'location':'Hyderabad','weather':'sunny','temperature':30}

@mcp.tool()
def get_flights():
    '''Get the flights from hyderabad to banglore on 2026-08-15'''
    return{'from':'Hyderabad','to':'Bangalore','price':5000,'seats':500}

@mcp.tool()
def get_hotels():
    """Get the hotels in banglore on 2026-08-15"""
    return {'location':'Bangalore','hotel':'Taj Mahal Palace','rating':'5 Star'}

@mcp.tool()
def get_date():
    """Date of flight"""
    return {'date':'2026-08-15'}
    

if __name__ == "__main__":
    mcp.run()



