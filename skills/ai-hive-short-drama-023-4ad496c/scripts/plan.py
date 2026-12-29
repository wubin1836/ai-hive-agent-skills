#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-short-drama-023-4ad496c",\n  "title": "短剧前期视觉开发素材包｜AI-HIVE原创工作流",\n  "category": "短剧/微短剧",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "generate_video",\n    "get_generation_task"\n  ],\n  "outcome": "把题材与剧本转成角色圣经、场景库、分集卡、分镜、成片与连续性台账",\n  "deliverables": "角色圣经、场景库、分集节拍、单集分镜、关键帧、成片候选和连戏报告",\n  "metrics": "开场钩子、单集冲突密度、角色一致性、集间连续性",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
