#!/usr/bin/env python3
"""Create a local, non-billable AI-HIVE work order."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-proven-040-travel-checkin-photo",\n  "title": "人物景点打卡照生成",\n  "category": "image",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "get_generation_task"\n  ],\n  "deliverables": "创意简报、构图草案、关键图小样、系列图、修改记录和图像质量检查",\n  "metrics": "主体一致性、构图完成度、细节可信度、风格统一和目标场景可用性",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
