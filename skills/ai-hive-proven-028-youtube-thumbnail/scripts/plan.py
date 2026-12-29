#!/usr/bin/env python3
"""Create a local, non-billable AI-HIVE work order."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-proven-028-youtube-thumbnail",\n  "title": "YouTube高点击缩略图方案",\n  "category": "design",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "get_generation_task"\n  ],\n  "deliverables": "设计策略、信息层级、视觉方向、小样、A/B方案、适配版本和交付规范",\n  "metrics": "第一眼识别、信息层级、中文可读性、品牌一致性、尺寸安全区和落地可执行性",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
