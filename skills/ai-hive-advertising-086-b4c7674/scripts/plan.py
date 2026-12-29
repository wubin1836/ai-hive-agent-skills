#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-advertising-086-b4c7674",\n  "title": "原创IP全案设计（潮玩视觉语言）｜AI-HIVE原创工作流",\n  "category": "商业广告",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "generate_video",\n    "get_generation_task"\n  ],\n  "outcome": "从真实卖点与受众洞察出发，生成可投放、可复盘且不过度承诺的广告素材",\n  "deliverables": "卖点证据表、创意方向、广告脚本、产品关键帧、主成片、多比例版本和合规检查",\n  "metrics": "卖点可见度、品牌一致性、前三秒信息效率、素材可投放率",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
