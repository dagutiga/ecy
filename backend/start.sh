#!/bin/bash
#
# 二次元联名活动查询平台 - 后端启动脚本
# 用法: ./start.sh
#

cd "$(dirname "$0")"

# 配置
HOST=${HOST:-"0.0.0.0"}
PORT=${PORT:-"8000"}
LOG_FILE="app.log"
PID_FILE="app.pid"

# 检查 Python 环境
if ! command -v python3 &> /dev/null; then
    echo "Error: python3 not found"
    exit 1
fi

# 检查依赖
if ! python3 -c "import fastapi, uvicorn" 2>/dev/null; then
    echo "Installing dependencies..."
    pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
fi

# 停止已有进程
if [ -f "$PID_FILE" ]; then
    OLD_PID=$(cat "$PID_FILE")
    if kill -0 "$OLD_PID" 2>/dev/null; then
        echo "Stopping existing process (PID: $OLD_PID)..."
        kill "$OLD_PID" 2>/dev/null
        sleep 1
    fi
    rm -f "$PID_FILE"
fi

# 启动服务
echo "Starting ECY Backend Server..."
echo "Host: $HOST"
echo "Port: $PORT"
echo "Log file: $LOG_FILE"

nohup python3 -m uvicorn app:app --host "$HOST" --port "$PORT" > "$LOG_FILE" 2>&1 &
NEW_PID=$!

echo "$NEW_PID" > "$PID_FILE"
echo "Server started with PID: $NEW_PID"

# 等待服务启动
sleep 2

# 检查服务状态
if kill -0 "$NEW_PID" 2>/dev/null; then
    echo "Server is running!"
    echo "API docs: http://localhost:$PORT/docs"
else
    echo "Server failed to start. Check $LOG_FILE for details."
    cat "$LOG_FILE"
    exit 1
fi
