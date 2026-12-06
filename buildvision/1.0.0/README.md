# BuildVision Hazards v0.3

Constructelligence 发布的 BuildVision Hazards v0.3。原权重使用 AGPL-3.0，上游模型卡注明训练数据为 CC BY 4.0。边视 1.0.0 原样携带上游 ONNX，并增加 RK3588 FP16 转换版本。[上游固定修订 79673cf](https://huggingface.co/constructelligence/construction-site-safety-hazards/tree/79673cff5a8bb249fc8ec9cca3daa19e2ef95191) · [AGPL-3.0 全文](../../licenses/AGPL-3.0.txt)

| 文件 | 内容 |
| --- | --- |
| [原始 PyTorch 权重](upstream/buildvision-hazards-v0.3.pt) | 发布方检查点，可用于修改或重新导出 |
| [原始 ONNX 权重](upstream/buildvision-hazards-v0.3.onnx) | 转换输入，与整机包的 ONNX 逐字节一致 |
| [上游配置](upstream/config.json) · [推理示例](upstream/predict_onnx.py) | 固定版本的上游源码和配置 |
| [转换脚本](convert.py) · [转换配置](conversion.json) | 边视 1.0.0 使用的 BuildVision 转换逻辑、编译选项和模型尺寸 |
| [盒内 RKNN](release/model.rknn) · [标签](release/labels.txt) · [张量尺寸](release/model.rknn.shape) · [输出格式](release/output-format.txt) | 边视 1.0.0 随附文件 |
| [SHA-256 清单](SHA256SUMS) | 核对本目录文件 |

## 复现 RKNN 转换

在官方 RKNN-Toolkit2 2.5.0 支持的 Linux Python 环境使用 ONNX 1.16.1 与 NumPy 1.26.4。将工作目录切换到本目录后运行下面的命令。[Rockchip 工具链](https://github.com/airockchip/rknn-toolkit2/tree/v2.5.0)

```bash
sha256sum -c SHA256SUMS
python convert.py --output build/model.rknn
```

转换沿用原 ONNX 的 640×640 RGB 输入，编译前把输出从 `[1, 18, 8400]` 变成 `[1, 18, 1, 8400]`，并关闭 `seperate_conv_rs_split`。目标平台为 RK3588，FP16 构建无需 INT8 校准数据。边视使用固定的 `[1, 18, 8400]` 输出视图解码。

2026-12-06 使用上述工具链重新构建成功。编译器生成的二进制在重复构建中存在字节差异。可按本目录校验清单核对随盒发出的固定版本。
