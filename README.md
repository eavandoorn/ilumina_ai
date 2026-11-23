To start this project:
- Ensure Ollama is running the necessary models on the default endpoint
- Ensure docker is running (via docker app)
- Open the continue extension in VS Code, and check the MCP server(s):
    * If necessary reload the developer window (CMD + SHIFT + P, then select that option) and ensure the github MCP server is running
- Validate that both containers of the QDrant VectorDB are running and accessible (query the port using python to see whether the collection 'skills' exists)