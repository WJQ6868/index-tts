#!/bin/bash
# 改进的停止服务脚本 - index-tts

echo "正在停止 index-tts 服务..."

SERVICE_PATH="/home/bairuowei/index-tts"
SERVICE_PORT=17861

cd "$SERVICE_PATH"

# 通过PID文件停止
for PID_FILE in "index-tts.pid" "server.pid" "app.pid"; do
    if [ -f "$PID_FILE" ]; then
        PID=$(cat "$PID_FILE")
        if ps -p $PID > /dev/null 2>&1; then
            echo "停止进程 $PID..."
            kill $PID 2>/dev/null || true
            sleep 2
            ps -p $PID > /dev/null 2>&1 && kill -9 $PID 2>/dev/null || true
        fi
        rm -f "$PID_FILE"
    fi
done

# 通过端口停止（只停止17861端口）
if command -v lsof > /dev/null; then
    PIDS=$(lsof -ti:$SERVICE_PORT 2>/dev/null)
    if [ -n "$PIDS" ]; then
        echo "停止占用端口 $SERVICE_PORT 的进程"
        for PID in $PIDS; do
            kill $PID 2>/dev/null || true
            sleep 1
            ps -p $PID > /dev/null 2>&1 && kill -9 $PID 2>/dev/null || true
        done
    fi
fi

# 通过路径匹配停止
PIDS=$(pgrep -f "$SERVICE_PATH" 2>/dev/null)
if [ -n "$PIDS" ]; then
    for PID in $PIDS; do
        CMD=$(ps -p $PID -o args= 2>/dev/null)
        if [[ "$CMD" == *"python"* ]] && [[ "$CMD" == *"$SERVICE_PATH"* ]]; then
            kill $PID 2>/dev/null || true
            sleep 1
            ps -p $PID > /dev/null 2>&1 && kill -9 $PID 2>/dev/null || true
        fi
    done
fi

# 最终清理
lsof -ti:$SERVICE_PORT 2>/dev/null | xargs -r kill -9 2>/dev/null || true

echo "index-tts 服务已完全停止"
