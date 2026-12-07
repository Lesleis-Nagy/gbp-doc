import time
import torch

print("PyTorch version :", torch.__version__)
print("Built for CUDA  :", torch.version.cuda)
print("CUDA available  :", torch.cuda.is_available())


def time_matmul(device, n=4000, repeats=5):
    """Average time (seconds) to multiply two n-by-n matrices on `device`."""
    a = torch.rand(n, n, device=device)
    b = torch.rand(n, n, device=device)
    c = a @ b  # warm-up run, not timed
    if device.type == "cuda":
        torch.cuda.synchronize()  # wait for the GPU to finish
    start = time.perf_counter()
    for _ in range(repeats):
        c = a @ b
    if device.type == "cuda":
        torch.cuda.synchronize()
    return (time.perf_counter() - start) / repeats, c


cpu_time, _ = time_matmul(torch.device("cpu"))
print(f"CPU time        : {cpu_time * 1000:.1f} ms per multiply")

if not torch.cuda.is_available():
    raise SystemExit("PyTorch cannot see the NVIDIA GPU.")

print("GPU name        :", torch.cuda.get_device_name(0))
gpu_time, result = time_matmul(torch.device("cuda"))
print(f"GPU time        : {gpu_time * 1000:.1f} ms per multiply")
print(f"Speed-up        : {cpu_time / gpu_time:.1f}x")
print("Result lives on :", result.device)
print(f"GPU memory used : {torch.cuda.memory_allocated() / 2**20:.0f} MiB")