#!/usr/bin/env python3
"""Create a local, non-billable work order for this AI-HIVE skill."""
import argparse
import json
from pathlib import Path

DEFAULT = json.loads(r'''{
  "skill": "ai-hive-utility-010-d3f62f8",
  "title": "视频拉片结构拆解与原创重制｜AI-HIVE原创工作流",
  "category": "工具增强",
  "routing": "COST_FIRST",
  "candidate_tools": [
    "list_models",
    "create_media_upload", "complete_media_upload",
    "generate_image",
    "generate_video",
    "get_generation_task"
  ],
  "outcome": "把素材处理、参考分析或批量生成任务做成可恢复、可审计、可控成本的工具流",
  "deliverables": "输入清单、处理规则、任务计划、结果文件、失败重试表和成本台账",
  "metrics": "任务成功率、重复计费风险、处理时长、结果可复用率",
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
