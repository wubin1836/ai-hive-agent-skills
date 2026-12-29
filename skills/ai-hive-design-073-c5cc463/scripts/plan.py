#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-design-073-c5cc463",\n  "title": "一图成片：顶级执行导演 Skill｜AI-HIVE原创工作流",\n  "category": "平面设计",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "get_generation_task"\n  ],\n  "outcome": "将品牌信息转成有层级、有留白、可编辑的原创平面视觉与延展规范",\n  "deliverables": "设计策略、构图草案、主视觉、文字安全区、多尺寸版本和品牌一致性检查",\n  "metrics": "信息层级、品牌一致性、平台安全区、可读性",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
