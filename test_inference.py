from indextts.infer_v2 import IndexTTS2

print("正在初始化 IndexTTS2...")
tts = IndexTTS2(
    cfg_path="checkpoints/config.yaml",
    model_dir="checkpoints",
    use_fp16=False,
    use_cuda_kernel=False,
    use_deepspeed=False
    # 不指定 device，让它自动选择 cuda:0（因为 CUDA_VISIBLE_DEVICES=1 已经映射了）
)

print("正在进行推理测试...")
try:
    tts.infer(
        spk_audio_prompt='examples/voice_10.wav',
        text="测试语音合成功能",
        output_path="test_output.wav",
        verbose=True
    )
    print("✅ 推理成功完成！")
except Exception as e:
    print(f"❌ 推理失败: {e}")
    import traceback
    traceback.print_exc()
