from fastmcp import FastMCP
from mcpServer import tools_labo, tools_rag
import asyncio
from fastapi import FastAPI
from contextlib import asynccontextmanager

from db.database import init_db
mcp_server = FastMCP("Automobiles MCP Server")
tools_rag.register_tools(mcp_server)
tools_labo.register_tools(mcp_server)

@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await init_db()
    yield
    client.close()
    print("Connexion MongoDB fermée proprement")

app = FastAPI(
    title="FastAPI + Beanie + PyMongo (structure propre)",
    lifespan=lifespan
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to FastAPI!"}




async def main():
    # Init DB avant le lancement du serveur
    print(" MongoDB connecté")
    await init_db()
    # Lancer le serveur (bloquant)
    await mcp_server.run_async(
        transport="streamable-http",
        host="127.0.0.1",
        port=8002,
        path="/mcp",
    )

if __name__ == "__main__":
    asyncio.run(main())
