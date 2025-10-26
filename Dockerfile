FROM python:3.11-slim

# 环境
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# 先装依赖以提升缓存命中
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 拷贝代码
COPY . .

# 暴露端口（平台通常会注入 $PORT）
EXPOSE 8080

# 使用 uvicorn 常驻，增大 keep-alive 以支持长会话
# 大多数平台会设置 $PORT；本地默认 8080
CMD ["sh", "-c", "uvicorn api.index:app --host 0.0.0.0 --port ${PORT:-8080} --timeout-keep-alive 300"]
