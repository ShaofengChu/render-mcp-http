from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from mcp_server import app as mcp_asgi_app

# 必须：把 FastMCP 的 lifespan 交给父应用，初始化内部 TaskGroup
app = FastAPI(title="MCP (HTTP + FastAPI)", lifespan=mcp_asgi_app.lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "ok", "service": "mcp-http", "mcp_endpoint": "/mcp/"}

# 挂到根，让子应用自己管理 /mcp/ 路径
app.mount("/", mcp_asgi_app)
