# 边视 AI 盒子第三方模型说明

本页对应边视整机包 1.0.0。下表记录包内模型的来源、上游许可和使用格式。[模型文件校验值](SHA256SUMS-1.0.0)

## BuildVision Hazards v0.3

客户可免费下载本版本使用的原始 PyTorch 权重、原版 ONNX、RK3588 转换脚本和配置。该目录同时包含随盒分发的 RKNN、标签和模型输出格式。权重及对应发布材料适用 AGPL-3.0。[BuildVision 1.0.0 材料](buildvision/1.0.0) · [许可证全文](licenses/AGPL-3.0.txt)

## 模型清单

| 模型及目录 | 整机包内格式 | 上游披露的权重许可与来源 |
| --- | --- | --- |
| PP-YOLOE-S COCO（`common_objects`） | ONNX、RKNN INT8 | 权重条款待确认。Rockchip Model Zoo 和 PaddleDetection 的仓库采用 Apache-2.0。[文件核对与许可依据](PP-YOLOE-S.md) |
| Survany YOLOX-Tiny 火焰烟雾（`survany_fire_smoke`） | 原版 ONNX、RKNN FP16 | Apache-2.0。[发布方模型卡](https://github.com/PacifAIst/survany/blob/main/models/fire-smoke/MODEL_CARD.md) |
| Infra PPE RF-DETR Small 与头部分类器（`ppe`） | ONNX、头部分类器另有 RKNN FP16 | Apache-2.0。[发布方固定版本](https://huggingface.co/infra-intelligence/ppe-rfdetr-small/tree/9e01a6f2b8d434df6ca9c664711eb0d07e18c076) · [NOTICE](licenses/Infra-PPE-NOTICE.txt) · [归属表](licenses/Infra-PPE-ATTRIBUTION.csv) |
| OpenCV Zoo MediaPipe 人体检测与姿态（`pose`） | 原版 ONNX、RKNN FP16 | Apache-2.0。[人体检测](https://github.com/opencv/opencv_zoo/tree/main/models/person_detection_mediapipe) · [姿态估计](https://github.com/opencv/opencv_zoo/tree/main/models/pose_estimation_mediapipe) |
| FrameFind 口罩分类与 Qualcomm 人脸检测（`mask`） | ONNX、RKNN FP16 | 口罩分类为 MIT，人脸检测为 Apache-2.0。[口罩分类固定版本](https://github.com/moraxh/FrameFind/tree/3c69676cbcd44a47ab083b541b56c050dbc0b1b5/models/mask/v1) · [版权和 MIT 全文](licenses/FrameFind-MIT.txt) · [Qualcomm 人脸模型](https://huggingface.co/qualcomm/MediaPipe-Face-Detection) |
| RF-DETR Medium Hazard Tracking（`hazard`） | 由原始 PTH 导出为 ONNX，再转换 RKNN FP16 | Apache-2.0。[发布方固定版本](https://huggingface.co/wuhisbajsi/rfdetr-medium-hazard-tracking/tree/e05314af943be891ad9bbe94d42d9cd9383b6c02) |
| Intel 0039 车色与车型（`vehicle_attributes`） | OpenVINO FP32 IR 转 ONNX，再转换 RKNN FP16 | Apache-2.0。[Intel 模型页](https://github.com/openvinotoolkit/open_model_zoo/tree/master/models/intel/vehicle-attributes-recognition-barrier-0039) |
| 阿里 DAMO-YOLO-S 烟支（`damo_smoking`） | 从 PT 导出 ONNX，再转换 RKNN FP16 | Apache-2.0。[ModelScope 模型卡](https://modelscope.cn/models/iic/cv_tinynas_object-detection_damoyolo_cigarette) |
| Constructelligence BuildVision Hazards v0.3（`buildvision`） | 原版 ONNX、RKNN FP16 | AGPL-3.0。[发布方模型卡](https://huggingface.co/constructelligence/construction-site-safety-hazards) · [原始文件及转换材料](buildvision/1.0.0) |
| builtbyd3v Spot Wet Floor ConvNeXt Tiny（`wet_floor`） | 原版 Q8 ONNX。RKNN FP16 由同一修订的全精度 ONNX 转换 | CC BY 4.0。[发布方及数据归属](https://huggingface.co/builtbyd3v/spot-wetfloor-convnext-tiny/tree/942bd9c786bcb4b0e3b1521c6763a88a66134e6e) · [许可证全文](licenses/CC-BY-4.0.txt) |

[Apache-2.0 许可证全文](licenses/Apache-2.0.txt) · [各组件版权与许可文件](licenses)
