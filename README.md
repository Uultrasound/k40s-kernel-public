# k40s-kernel-public

Self-built KernelSU kernel for Redmi K40S (munch, SM8250-AC).

## Source

- Kernel: [CN-Scars/pixel_experience_kernel_xiaomi_sm8250_kernelSU](https://github.com/CN-Scars/pixel_experience_kernel_xiaomi_sm8250_kernelSU) branch `thirteen` (Android 13 / 4.19, complete munch device configs, no MODVERSIONS/DYNAMIC_DEBUG)
- Toolchain: LineageOS prebuilt clang r416183b
- KSU: KernelSU v0.9.5 (last non-GKI release)

## Build

GitHub Actions, ubuntu-22.04. Trigger on push to `main` or manual dispatch.

## Output

Artifact `kernel-image` contains `Image` / `Image.gz`. Repack into `boot.img` with the stock munch header (v3) before flashing.
