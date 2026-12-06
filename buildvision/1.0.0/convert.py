# SPDX-License-Identifier: AGPL-3.0-only
"""Build the Bianshi AI 1.0.0 RK3588 export of BuildVision Hazards v0.3."""

import argparse
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import json

import onnx
from onnx import helper, numpy_helper
import numpy as np
from rknn.api import RKNN


def prepare_graph(source, config):
    graph = onnx.load(source)
    initializers = {initializer.name for initializer in graph.graph.initializer}
    inputs = [value for value in graph.graph.input if value.name not in initializers]
    if len(inputs) != 1:
        raise ValueError("expected one model input")
    dimensions = inputs[0].type.tensor_type.shape.dim
    if not dimensions[0].dim_value:
        dimensions[0].dim_value = 1
    if [dimension.dim_value for dimension in dimensions] != config["input_shape"]:
        raise ValueError("unexpected input shape")

    result = graph.graph.output[0]
    dimensions = result.type.tensor_type.shape.dim
    if [dimension.dim_value for dimension in dimensions] != config["original_output_shape"]:
        raise ValueError("unexpected output shape")

    axis = config["output_unsqueeze_axis"]
    original_name = result.name
    output_node = next(node for node in graph.graph.node if original_name in node.output)
    output_node.output[0] = "decoded_rank3"
    graph.graph.initializer.append(
        numpy_helper.from_array(np.array([axis], dtype=np.int64), name="rknn_unsqueeze_axis")
    )
    graph.graph.node.append(
        helper.make_node(
            "Unsqueeze", ["decoded_rank3"], [original_name], name="rknn_output_rank4", axes=[axis]
        )
    )
    dimensions[axis].dim_value = 1
    dimensions.add().dim_value = config["original_output_shape"][-1]
    onnx.checker.check_model(graph)
    return graph


def check_result(stage, code):
    if code != 0:
        raise RuntimeError(f"{stage} returned {code}")


def main():
    command = argparse.ArgumentParser(description=__doc__)
    command.add_argument("--output", type=Path, required=True)
    args = command.parse_args()
    here = Path(__file__).resolve().parent
    config = json.loads((here / "conversion.json").read_text())
    source = here / config["source"]["path"]
    if sha256(source.read_bytes()).hexdigest() != config["source"]["sha256"]:
        raise ValueError("upstream ONNX checksum mismatch")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    settings = config["rknn"]
    with TemporaryDirectory() as temporary:
        prepared = Path(temporary) / "model.onnx"
        onnx.save_model(prepare_graph(source, config), prepared)
        engine = RKNN(verbose=False)
        try:
            check_result(
                "config",
                engine.config(target_platform=settings["target_platform"], disable_rules=settings["disable_rules"]),
            )
            check_result("load_onnx", engine.load_onnx(model=str(prepared)))
            check_result("build", engine.build(do_quantization=settings["do_quantization"]))
            check_result("export", engine.export_rknn(str(args.output)))
        finally:
            engine.release()


if __name__ == "__main__":
    main()
