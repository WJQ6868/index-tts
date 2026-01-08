# Index-TTS 未使用脚本标记

## 📋 脚本使用情况分析

### ✅ 正在使用的脚本（请勿删除）
- `start_gpu1.sh` - 生产环境启动脚本（在 bigmodel_env 中配置）
- `stop.sh` - 停止服务脚本（在 bigmodel_env 中配置）
- `webui.py` - 主程序文件

### ❌ 未使用的脚本（可以删除或归档）

#### Shell 脚本
1. **astart.sh** (1.2K)
   - 说明：FaceFusion 的启动脚本，放错位置了
   - 建议：删除或移动到 FaceFusion 项目目录

2. **start.sh** (1.6K)
   - 说明：旧版本启动脚本，已被 `start_gpu1.sh` 替代
   - 建议：可以删除

3. **start2.sh** (1.2K)
   - 说明：旧版本启动脚本（使用 GPU0 和 uv run），已被 `start_gpu1.sh` 替代
   - 建议：可以删除

4. **start_gpu1_debug.sh** (408B)
   - 说明：调试版本启动脚本，仅用于调试
   - 建议：保留但重命名为 `start_gpu1_debug.sh.bak` 或移动到 `tools/` 目录

5. **monitor.sh** (340B)
   - 说明：监控脚本，但检查的是端口 17860 和 7869（实际使用的是 17861），已过时
   - 建议：删除或更新端口配置

6. **cleanup_root.sh** (1.2K)
   - 说明：一次性清理脚本，用于清理备份文件
   - 建议：删除或移动到 `tools/` 目录

#### Python 文件
1. **webui2.py** (21K)
   - 说明：旧版本的 webui 文件，已被 `webui.py` 替代
   - 建议：可以删除

2. **webui3.py** (19K)
   - 说明：旧版本的 webui 文件，已被 `webui.py` 替代
   - 建议：可以删除

3. **guitest.py** (11K)
   - 说明：GPU 可用性测试脚本，仅用于测试
   - 建议：保留但移动到 `tests/` 目录或重命名为 `guitest.py.bak`

4. **test_inference.py** (700B)
   - 说明：推理测试脚本，仅用于测试
   - 建议：保留但移动到 `tests/` 目录或重命名为 `test_inference.py.bak`

## 🗑️ 建议删除的文件（总计约 57K）
```bash
# 可以安全删除的旧脚本
rm -f astart.sh start.sh start2.sh monitor.sh cleanup_root.sh
rm -f webui2.py webui3.py
```

## 📦 建议归档的文件（测试/调试脚本）
```bash
# 创建归档目录
mkdir -p tools tests

# 移动调试和测试脚本
mv start_gpu1_debug.sh tools/
mv guitest.py tests/
mv test_inference.py tests/
```

---
*生成时间: $(date)*
*分析依据: bigmodel_env/models_config.json 配置和脚本内容分析*

## ✅ 已删除的旧版本文件（$(date +%Y-%m-%d)）

以下文件已被删除：
- ✅ astart.sh
- ✅ start.sh  
- ✅ start2.sh
- ✅ monitor.sh
- ✅ cleanup_root.sh
- ✅ webui2.py
- ✅ webui3.py

## 📦 保留的测试/调试文件

以下文件保留但标记为测试/调试用途：
- `start_gpu1_debug.sh` - 调试版本启动脚本
- `guitest.py` - GPU 测试脚本
- `test_inference.py` - 推理测试脚本

