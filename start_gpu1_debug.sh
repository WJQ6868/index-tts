#!/bin/bash
cd /home/bairuowei/index-tts
source .venv/bin/activate
export CUDA_VISIBLE_DEVICES=1
export CUDA_LAUNCH_BLOCKING=1

pkill -f "webui.py.*--port 17861" 2>/dev/null || true
sleep 3

echo "启动 WebUI (调试模式)..."
CUDA_VISIBLE_DEVICES=1 CUDA_LAUNCH_BLOCKING=1 nohup python webui.py --port 17861 > webui_gpu1.log 2>&1 &
WEBUI_PID=$!
echo $WEBUI_PID > webui_gpu1.pid
echo "进程ID: $WEBUI_PID"
