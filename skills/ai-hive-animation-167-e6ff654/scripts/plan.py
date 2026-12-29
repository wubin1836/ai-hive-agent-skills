#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-animation-167-e6ff654",\n  "title": "8bit 像素复古街机导演｜AI-HIVE原创工作流",\n  "category": "动漫游戏",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "generate_video",\n    "get_generation_task"\n  ],\n  "outcome": "用原创角色资产、镜头语法和一致性约束完成动画或游戏向内容，不复刻受保护IP",\n  "deliverables": "原创世界观卡、角色设定、场景设定、动作分镜、关键帧、动画片段和一致性检查",\n  "metrics": "角色一致性、动作可读性、场景连续性、IP原创度",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
