#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads(r'''{
  "skill": "ai-hive-vlog-071-437563a",
  "title": "你的女友已上线 | 沉浸式POV互动视频｜AI-HIVE原创工作流",
  "category": "生活Vlog",
  "routing": "SPEED_FIRST",
  "candidate_tools": [
    "list_models",
    "create_media_upload", "complete_media_upload",
    "generate_image",
    "generate_video",
    "get_generation_task"
  ],
  "outcome": "把真实经历或授权素材组织成自然、连贯、有人物视角的生活内容",
  "deliverables": "内容线索表、旁白结构、镜头清单、补充画面、成片候选和发布文案",
  "metrics": "真实感、叙事连贯度、人物一致性、平台完播潜力",
  "paid_actions_require_confirmation": true,
  "publish_requires_confirmation": true
}''')

parser = argparse.ArgumentParser()
parser.add_argument("--brief", required=True, help="用户任务简述")
parser.add_argument("--output", default="work-order.json")
args = parser.parse_args()
data = dict(DEFAULT)
data["brief"] = args.brief
data["status"] = "PLAN_ONLY_NO_PAID_CALL"
Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(args.output)
