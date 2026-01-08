# Index-TTX2 模型 GPU1 部署说明

## 部署信息
- **模型名称**: index-ttx2
- **运行GPU**: GPU1 (NVIDIA GeForce RTX 4090)
- **端口**: 17861
- **显存占用**: 约15.5GB
- **进程ID**: 已保存在 webui_gpu1.pid

## 环境配置
- **CUDA设备**: CUDA_VISIBLE_DEVICES=1
- **项目路径**: /home/bairuowei/index-tts
- **虚拟环境**: .venv (自动激活)

## 启动脚本
已创建专用的GPU1启动脚本: `start_gpu1.sh`

### 启动服务
```bash
cd /home/bairuowei/index-tts
./start_gpu1.sh
```

### 停止服务
```bash
cd /home/bairuowei/index-tts
./stop.sh
```

### 查看日志
```bash
cd /home/bairuowei/index-tts
tail -f webui_gpu1.log
```

### 查看进程
```bash
ps aux | grep "webui.py --port 17861"
```

### 查看GPU使用情况
```bash
nvidia-smi --id=1
```

## 访问地址
- **本地**: http://localhost:17861
- **局域网**: http://192.168.3.136:17861

## BigModel配置
bigmodel_env 中的配置已更新:
- start_script: start_gpu1.sh
- service_path: /home/bairuowei/index-tts

## 注意事项
1. 确保GPU1有足够的显存（至少20GB）
2. 启动时会自动停止旧的进程
3. 日志文件: webui_gpu1.log
4. PID文件: webui_gpu1.pid

## 当前状态
✅ 服务已在 GPU1 上成功运行
✅ 端口 17861 正常响应
✅ Gradio Web界面可访问
✅ BigModel配置已更新

部署时间: $(date)
