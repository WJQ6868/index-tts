#!/bin/bash
# Index-tts2 服务管理脚本 - 支持监控和自动重启

ServicePath="/home/bairuowei/index-tts"
ServicePort=17861
ServiceName="Index-tts2"

monitor() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] Monitoring $ServiceName service..."
    
    # 检查端口是否被占用
    if [ -n "$(lsof -i:$ServicePort | grep 'LISTEN')" ]; then
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] Service is running on port $ServicePort."
    else
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] Service is not running. Starting $ServiceName..."
        
        # 进入项目目录并执行启动脚本
        cd $ServicePath
        ./start.sh >> index_tts_monitor.log 2>&1
        
        echo "[$(date '+%Y-%m-%d %H:%M:%S')] $ServiceName start command executed."
    fi
}

start() {
    echo "Starting $ServiceName service..."
    if [ -n "$(lsof -i:$ServicePort | grep 'LISTEN')" ]; then
        echo "Service is already running on port $ServicePort."
    else
        cd $ServicePath && ./start.sh
    fi
}

stop() {
    echo "Stopping $ServiceName service..."
    cd $ServicePath && ./stop.sh
}

status() {
    echo "Checking $ServiceName service status..."
    if [ -n "$(lsof -i:$ServicePort | grep 'LISTEN')" ]; then
        echo "Service is running on port $ServicePort."
        if [ -f "$ServicePath/webui_gpu1.pid" ]; then
            PID=$(cat "$ServicePath/webui_gpu1.pid")
            echo "Process ID: $PID"
            ps -p $PID -o pid,cmd,%cpu,%mem 2>/dev/null || echo "Process not found"
        fi
    else
        echo "Service is not running."
    fi
}

restart() {
    echo "Restarting $ServiceName service..."
    stop
    sleep 3
    start
}

case "$1" in
    monitor)
        monitor
        ;;
    start)
        start
        ;;
    stop)
        stop
        ;;
    status)
        status
        ;;
    restart)
        restart
        ;;
    *)
        echo "Usage: $0 {monitor|start|stop|status|restart}"
        exit 1
esac
