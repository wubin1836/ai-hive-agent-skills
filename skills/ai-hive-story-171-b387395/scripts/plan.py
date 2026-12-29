#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-story-171-b387395",\n  "title": "故事驱动型视频·Kling 3.0 Omni路线｜AI-HIVE原创工作流",\n  "category": "剧情短片",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "generate_video",\n    "get_generation_task"\n  ],\n  "outcome": "把故事目标转成角色弧光、场景、分镜、镜头和可续跑的视频任务",\n  "deliverables": "故事梗概、人物与场景设定、分镜表、关键帧、分镜视频、粗剪成片和连续性检查",\n  "metrics": "叙事清晰度、角色一致性、镜头可剪辑率、返工次数",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
