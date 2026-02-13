from mcp.server.fastmcp import FastMCP 
from src.job_api import fetch_linkedin_jobs, fetch_naukri_jobs ## We will be creating tools with the help of these two functions

mcp = FastMCP("Job Recommender")

@mcp.tool()
async def fetchlinkedin(listofkey):
    return fetch_linkedin_jobs(listofkey)

@mcp.tool()
async def fetchnaukri(listofkey):
    return fetch_naukri_jobs(listofkey)

if __name__ == "__main__":
    mcp.run(transport='stdio')

# Make ensure u do this:
# uv add "mcp[cli]" ---> Installing this package
# To test this server we will be utilizing MCP Inspector
# Command: mcp dev mcp_server.py ---> Once u execute this command ur MCP Inspector will be running
# Localhost url will come at which it will be running, open it, ur interface will be there, click on "connect" it will be 
# connected to the server, now u click on "Tools" above ----> then click on "List Tools", ur tools available in the server will be listed.
# There u select the tool which u want to test, lets select fetchnaukri and then on the right hand side we will be able to test the tool
# There u enter the listofkey(Keywords) and then run tool to get the recommendations for job.
# Similarily we can test for the linkedin tool also.
# Now we can use this MCP server(tools) with any kind of clients, u can use ur claude desktop or Custom MCP client to use ur MCP server.
# For claude desktop u need to update your configuration/json file to use this particular tool in server from the Claude Desktop itself.

