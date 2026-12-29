#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads('{\n  "skill": "ai-hive-product-097-f81d0d1",\n  "title": "十二镜首饰细节与佩戴场景广告｜AI-HIVE原创工作流",\n  "category": "产品展示",\n  "routing": null,\n  "candidate_tools": [\n    "list_models",\n    "create_media_upload",\n    "complete_media_upload",\n    "generate_image",\n    "generate_video",\n    "get_generation_task"\n  ],\n  "outcome": "基于真实产品素材制作结构清晰、主体稳定、卖点可见的产品图与展示视频",\n  "deliverables": "产品事实卡、视觉方向、产品主图、细节图、展示分镜、主视频和多平台版本",\n  "metrics": "产品还原度、卖点识别度、画面一致性、渠道适配率",\n  "paid_actions_require_confirmation": true,\n  "publish_requires_confirmation": true,\n  "routingPreference": "QUALITY_FIRST"\n}')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
