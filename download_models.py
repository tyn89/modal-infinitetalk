import modal
app = modal.App("infinitetalk-download")
vol = modal.Volume.from_name("infinitetalk-models", create_if_missing=True)
image = modal.Image.debian_slim().pip_install("huggingface_hub")

@app.function(image=image, volumes={"/models": vol}, timeout=3*3600)
def download():
    from huggingface_hub import hf_hub_download as get, snapshot_download as snap
    wan = "/models/Wan2.1-I2V-14B-480P"
    snap("Wan-AI/Wan2.1-I2V-14B-480P", local_dir=wan, allow_patterns=["config.json", "models_t5_umt5-xxl-enc-bf16.pth", "models_clip_*.pth", "Wan2.1_VAE.pth", "diffusion_pytorch_model-*.safetensors", "google/umt5-xxl/*", "xlm-roberta-large/*"])
    vol.commit()
    w2v = "/models/chinese-wav2vec2-base"
    snap("TencentGameMate/chinese-wav2vec2-base", local_dir=w2v)
    get("TencentGameMate/chinese-wav2vec2-base", "model.safetensors", revision="refs/pr/1", local_dir=w2v)
    get("MeiGen-AI/InfiniteTalk", "single/infinitetalk.safetensors", local_dir="/models/InfiniteTalk/single")
    get("vrgamedevgirl84/Wan14BT2VFusioniX", "Wan2.1_I2V_14B_FusionX_LoRA.safetensors", subfolder="FusionX_LoRa", local_dir="/models/FusionX_LoRa")
    vol.commit()
    print("DONE")
