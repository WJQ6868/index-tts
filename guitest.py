#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GPU 可用性测试脚本
检测系统中的GPU数量、型号、内存、使用情况等信息
"""

import os
import sys
import subprocess
import platform
from typing import Dict, List, Optional

def run_command(cmd: str) -> tuple:
    """运行系统命令并返回结果"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        return result.returncode == 0, result.stdout.strip(), result.stderr.strip()
    except Exception as e:
        return False, "", str(e)

def check_nvidia_smi() -> Dict:
    """检查nvidia-smi信息"""
    success, stdout, stderr = run_command("nvidia-smi")
    if success:
        return {"available": True, "output": stdout, "error": ""}
    else:
        return {"available": False, "output": "", "error": stderr}

def check_pytorch_cuda() -> Dict:
    """检查PyTorch CUDA支持"""
    try:
        import torch
        cuda_available = torch.cuda.is_available()
        cuda_version = torch.version.cuda if cuda_available else "N/A"
        pytorch_version = torch.__version__
        
        if cuda_available:
            device_count = torch.cuda.device_count()
            device_names = []
            for i in range(device_count):
                device_names.append(torch.cuda.get_device_name(i))
            
            return {
                "available": True,
                "pytorch_version": pytorch_version,
                "cuda_version": cuda_version,
                "device_count": device_count,
                "device_names": device_names,
                "current_device": torch.cuda.current_device() if torch.cuda.is_available() else None
            }
        else:
            return {
                "available": False,
                "pytorch_version": pytorch_version,
                "cuda_version": "N/A",
                "device_count": 0,
                "device_names": [],
                "error": "CUDA not available"
            }
    except ImportError:
        return {
            "available": False,
            "error": "PyTorch not installed"
        }
    except Exception as e:
        return {
            "available": False,
            "error": f"Error checking PyTorch CUDA: {str(e)}"
        }

def check_pynvml_gpu_details() -> Dict:
    """使用pynvml获取详细GPU信息"""
    try:
        from pynvml import nvmlInit, nvmlShutdown, nvmlDeviceGetCount, nvmlDeviceGetHandleByIndex, \
                          nvmlDeviceGetName, nvmlDeviceGetMemoryInfo, nvmlDeviceGetUtilizationRates, \
                          nvmlDeviceGetTemperature, nvmlDeviceGetPowerUsage, nvmlDeviceGetFanSpeed
        
        nvmlInit()
        device_count = nvmlDeviceGetCount()
        
        gpu_info = []
        for i in range(device_count):
            handle = nvmlDeviceGetHandleByIndex(i)
            
            # 基本信息
            name = nvmlDeviceGetName(handle).decode('utf-8') if isinstance(nvmlDeviceGetName(handle), bytes) else str(nvmlDeviceGetName(handle))
            
            # 内存信息
            memory_info = nvmlDeviceGetMemoryInfo(handle)
            memory_total = memory_info.total / 1024 / 1024 / 1024  # GB
            memory_used = memory_info.used / 1024 / 1024 / 1024    # GB
            memory_free = memory_info.free / 1024 / 1024 / 1024    # GB
            
            # 利用率
            utilization = nvmlDeviceGetUtilizationRates(handle)
            gpu_util = utilization.gpu
            memory_util = utilization.memory
            
            # 温度
            try:
                temperature = nvmlDeviceGetTemperature(handle, 0)  # 0 = GPU temperature
            except:
                temperature = "N/A"
            
            # 功耗
            try:
                power_usage = nvmlDeviceGetPowerUsage(handle) / 1000  # W
                power_limit = "N/A"
                try:
                    power_limit = nvmlDeviceGetPowerManagementLimit(handle) / 1000  # W
                except:
                    pass
            except:
                power_usage = "N/A"
                power_limit = "N/A"
            
            # 风扇速度
            try:
                fan_speed = nvmlDeviceGetFanSpeed(handle)  # %
            except:
                fan_speed = "N/A"
            
            gpu_info.append({
                "id": i,
                "name": name,
                "memory_total_gb": round(memory_total, 2),
                "memory_used_gb": round(memory_used, 2),
                "memory_free_gb": round(memory_free, 2),
                "gpu_utilization": gpu_util,
                "memory_utilization": memory_util,
                "temperature": temperature,
                "power_usage_w": power_usage,
                "power_limit_w": power_limit,
                "fan_speed": fan_speed
            })
        
        nvmlShutdown()
        
        return {
            "available": True,
            "device_count": device_count,
            "devices": gpu_info
        }
        
    except ImportError:
        return {
            "available": False,
            "error": "pynvml not installed. Install with: pip install pynvml"
        }
    except Exception as e:
        return {
            "available": False,
            "error": f"Error accessing GPU details: {str(e)}"
        }

def check_system_info() -> Dict:
    """检查系统信息"""
    return {
        "platform": platform.platform(),
        "processor": platform.processor(),
        "python_version": sys.version,
        "cuda_visible_devices": os.environ.get('CUDA_VISIBLE_DEVICES', 'Not set')
    }

def test_gpu_availability() -> Dict:
    """测试GPU可用性"""
    results = []
    
    try:
        import torch
        if torch.cuda.is_available():
            device_count = torch.cuda.device_count()
            for i in range(device_count):
                try:
                    # 测试GPU是否真的可用
                    device = torch.device(f'cuda:{i}')
                    torch.cuda.synchronize(device)  # 等待GPU完成所有操作
                    
                    # 尝试在GPU上分配一个小张量
                    test_tensor = torch.tensor([1.0, 2.0, 3.0], device=device)
                    del test_tensor
                    torch.cuda.empty_cache()
                    
                    results.append({
                        "id": i,
                        "available": True,
                        "test_passed": True
                    })
                except Exception as e:
                    results.append({
                        "id": i,
                        "available": False,
                        "test_passed": False,
                        "error": str(e)
                    })
        else:
            results.append({
                "available": False,
                "error": "CUDA not available"
            })
    except Exception as e:
        results.append({
            "available": False,
            "error": f"Error testing GPU: {str(e)}"
        })
    
    return results

def main():
    print("🔍 GPU 可用性测试")
    print("=" * 50)
    
    # 系统信息
    print("\n📋 系统信息:")
    system_info = check_system_info()
    for key, value in system_info.items():
        print(f"  {key}: {value}")
    
    # nvidia-smi检查
    print("\n📊 NVIDIA-SMI 检查:")
    nvidia_info = check_nvidia_smi()
    if nvidia_info["available"]:
        print("  ✅ NVIDIA-SMI 可用")
        # 打印GPU摘要信息
        lines = nvidia_info["output"].split('\n')
        for line in lines[:10]:  # 只显示前10行，避免输出太长
            if 'GPU' in line or 'MiB' in line or 'C' in line or 'W' in line:
                print(f"  {line}")
    else:
        print(f"  ❌ NVIDIA-SMI 不可用: {nvidia_info['error']}")
    
    # PyTorch CUDA检查
    print("\n🔥 PyTorch CUDA 检查:")
    pytorch_info = check_pytorch_cuda()
    if pytorch_info["available"]:
        print("  ✅ PyTorch CUDA 支持")
        print(f"  PyTorch版本: {pytorch_info['pytorch_version']}")
        print(f"  CUDA版本: {pytorch_info['cuda_version']}")
        print(f"  GPU数量: {pytorch_info['device_count']}")
        if pytorch_info["device_names"]:
            for i, name in enumerate(pytorch_info["device_names"]):
                print(f"    GPU {i}: {name}")
    else:
        print(f"  ❌ PyTorch CUDA 不支持: {pytorch_info.get('error', 'Unknown error')}")
    
    # 详细GPU信息
    print("\n📈 详细GPU信息:")
    gpu_details = check_pynvml_gpu_details()
    if gpu_details["available"]:
        print(f"  GPU数量: {gpu_details['device_count']}")
        for gpu in gpu_details["devices"]:
            print(f"\n  🎯 GPU {gpu['id']}: {gpu['name']}")
            print(f"    显存总大小: {gpu['memory_total_gb']} GB")
            print(f"    显存已使用: {gpu['memory_used_gb']} GB")
            print(f"    显存可用: {gpu['memory_free_gb']} GB")
            print(f"    GPU利用率: {gpu['gpu_utilization']}%")
            print(f"    显存利用率: {gpu['memory_utilization']}%")
            if gpu['temperature'] != "N/A":
                print(f"    温度: {gpu['temperature']}°C")
            if gpu['power_usage_w'] != "N/A":
                print(f"    功耗: {gpu['power_usage_w']}W")
            if gpu['fan_speed'] != "N/A":
                print(f"    风扇速度: {gpu['fan_speed']}%")
    else:
        print(f"  ❌ 无法获取GPU详细信息: {gpu_details['error']}")
    
    # GPU可用性测试
    print("\n🧪 GPU 可用性测试:")
    gpu_tests = test_gpu_availability()
    if gpu_tests and gpu_tests[0].get("available"):
        for test in gpu_tests:
            if test.get("test_passed"):
                print(f"  ✅ GPU {test['id']} 测试通过")
            else:
                print(f"  ❌ GPU {test['id']} 测试失败: {test.get('error', 'Unknown error')}")
    else:
        print("  ❌ 所有GPU都不可用或无GPU")
    
    # 建议
    print("\n💡 建议:")
    if pytorch_info.get("available") and gpu_details.get("available"):
        if gpu_details["device_count"] >= 2:
            print("  ✅ 系统支持多GPU，可以运行多个IndexTTS实例")
            print("  💡 建议:")
            print("    - GPU 0: 运行在端口 7860")
            print("    - GPU 1: 运行在端口 7861")
            print("    - 使用 CUDA_VISIBLE_DEVICES=0 启动第一个实例")
            print("    - 使用 CUDA_VISIBLE_DEVICES=1 启动第二个实例")
        else:
            print("  ⚠️ 系统只有一个GPU，建议只运行一个IndexTTS实例")
    else:
        print("  ❌ GPU不可用，建议使用CPU模式运行")
        print("  💡 运行命令: python webui.py --device cpu")

if __name__ == "__main__":
    main()
