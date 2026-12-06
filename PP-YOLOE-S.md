# PP-YOLOE-S COCO 权重核对

边视 1.0.0 中的 `common_objects` 使用 Rockchip Model Zoo 提供的 PP-YOLOE-S COCO 640×640 ONNX。Rockchip 和 PaddleDetection 的仓库均标注 Apache-2.0。Rockchip 的示例在仓库之外提供 ONNX 下载，并把 PaddleDetection 列为模型来源。在这份 Rockchip ONNX 的发布页及文件元数据中，没有找到单独涵盖该权重和其转换件的许可说明。**这份权重及随盒 RKNN 的商用再分发授权尚未确认。** [Rockchip 示例与下载](https://github.com/airockchip/rknn_model_zoo/tree/main/examples/ppyoloe) · [Rockchip 仓库许可](https://github.com/airockchip/rknn_model_zoo/blob/main/LICENSE) · [PaddleDetection 仓库许可](https://github.com/PaddlePaddle/PaddleDetection/blob/release/2.6/LICENSE)

## 文件指纹

| 文件 | SHA-256 |
| --- | --- |
| 从 Rockchip 示例地址重新下载的 `ppyoloe_s.onnx` | `af72d05b33723f6d18f9784f6bba8e593a5554f465f1800d7ad1ba1e33e38b8a` |
| 边视 1.0.0 的 `common_objects/model.onnx` | `2532bedab6755eb90cb548bc5ca5747ad4bb1eefcd4aefa029703d9cc10223d3` |
| 边视 1.0.0 的 `common_objects/model.rknn` | `5dc28306ec1653538c3bca1f070b686cdea30ba1468190ff9b73ec7c5243dbd5` |

对比两个 ONNX 后确认，从 Rockchip 原图的输入列表中去掉 243 个已作为常量保存的输入声明，即得到边视的 ONNX。常量张量和计算图其余部分一致。随盒 RKNN 使用 RKNN-Toolkit2 1.6.0 从上述 Rockchip 权重转换为 RK3588 INT8。

PaddleDetection 另有公开问题询问 PP-YOLOE+_S COCO 权重的闭源商用分发，截至 2026-12-06 尚无公开答复。该问题涉及不同权重版本，用于了解官方授权说明的现状。[PaddleDetection #9499](https://github.com/PaddlePaddle/PaddleDetection/issues/9499)
