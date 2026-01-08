#!/bin/bash
# 在 GPU1 上启动 index-tts 服务

echo "正在启动 index-tts 服务 (GPU1)..."

# 进入项目目录
cd /home/bairuowei/index-tts

# 激活虚拟环境
source .venv/bin/activate

# 设置使用 GPU1
export CUDA_VISIBLE_DEVICES=0

# 停止现有的进程（如果有）
echo "🔄 检查并停止现有的 webui 进程..."
pkill -f "webui.py.*--port 17861" 2>/dev/null || true

# 等待进程完全停止，并检查端口是否释放
echo "⏳ 等待进程和端口释放..."
for i in {1..10}; do
    # 检查是否还有进程在运行
    if ! pgrep -f "webui.py.*--port 17861" > /dev/null; then
        # 检查端口是否已释放
        if ! lsof -i :17861 > /dev/null 2>&1 && ! netstat -tlnp 2>/dev/null | grep -q ":17861" && ! ss -tlnp 2>/dev/null | grep -q ":17861"; then
            echo "✅ 端口 17861 已释放"
            break
        fi
    fi
    if [ $i -eq 10 ]; then
        echo "⚠️  警告: 端口可能仍被占用，但继续启动..."
    fi
    sleep 2
done

# 额外等待确保端口完全释放
sleep 3

# 启动端口 17861 在 GPU1 上
echo "🚀 启动 WebUI (端口17861) 在 GPU1 上后台运行..."
CUDA_VISIBLE_DEVICES=0 nohup python webui.py --port 17861 > webui_gpu1.log 2>&1 &
WEBUI_PID=$!

# 等待一下确保启动
sleep 5

# 检查进程是否启动成功
echo "🔍 检查服务状态..."
if ps -p $WEBUI_PID > /dev/null 2>&1; then
    # 再次等待，确保服务完全启动
    sleep 10
    
    # 检查端口是否在监听
    if lsof -i :17861 > /dev/null 2>&1 || netstat -tlnp 2>/dev/null | grep -q ":17861" || ss -tlnp 2>/dev/null | grep -q ":17861"; then
        echo "✅ WebUI 服务在 GPU1 上启动成功!"
        echo "   端口: 17861"
        echo "   进程ID: $WEBUI_PID"
        echo "   GPU: 1 (CUDA_VISIBLE_DEVICES=1)"
        echo "   访问地址: http://192.168.3.136:17861"
        echo ""
        echo "📋 管理命令:"
        echo "   查看日志: tail -f webui_gpu1.log"
        echo "   停止服务: ./stop.sh"
        echo "   查看进程: ps -p $WEBUI_PID"
        echo ""
        
        # 保存PID到文件
        echo $WEBUI_PID > webui_gpu1.pid
        echo "💾 进程ID已保存到 webui_gpu1.pid"
    else
        echo "⚠️  进程已启动，但端口尚未监听，可能仍在加载中..."
        echo "   进程ID: $WEBUI_PID"
        echo "   请稍后检查日志: tail -f webui_gpu1.log"
        echo $WEBUI_PID > webui_gpu1.pid
    fi
else
    echo "❌ WebUI 启动失败"
    echo "查看错误日志:"
    tail -30 webui_gpu1.log
    exit 1
fi

echo ""
echo "🔍 当前运行的相关进程:"
ps aux | grep -E "(webui|17861)" | grep -v grep || echo "未找到相关进程"

echo ""
echo "🎮 GPU 使用情况:"
nvidia-smi --id=1 --query-gpu=index,name,memory.used,memory.total --format=csv
