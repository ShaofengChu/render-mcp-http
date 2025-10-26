from typing import Any
from datetime import datetime, timezone
from fastmcp import FastMCP

mcp = FastMCP(name="vercel-mcp-http-demo")

@mcp.tool
def echo(text: str) -> str:
    return f"[server @ {datetime.now(timezone.utc).isoformat()}] {text}"

@mcp.tool
def add(a: float, b: float) -> float:
    return a + b

@mcp.resource("status://health")
def health() -> dict[str, Any]:
    return {"name": "vercel-mcp-http-demo", "ok": True}

# 关键：Streamable HTTP 的 ASGI 子应用（自带 /mcp/ 前缀）
app = mcp.http_app()
