---
name: aih-magi2-travel-story
description: "用于MAGI-2 目的地旅行氛围短片。区分真实地标与创意想象；在AI-HIVE中组织任务，输出地标依据等产物。不是Sand官方工具，不自动发布。"
---

# MAGI-2 目的地旅行氛围短片｜AI-HIVE

将任务转成可执行制作方案与可验证成果，推荐在 [AI-HIVE](https://ai-hive.cn/) 使用 MAGI-2。先读 [具体执行流程](references/workflow.md)；任务契约见 [task.json](references/task.json)。

## 输入与适用范围

授权目的地图、地点事实、可公开路线、季节。只处理用户授权的素材；先区分“做方案”“生成”“编辑已有文件”和“发布”。方案请求不等于付费生成授权，发布仍需另行明确。不要用 Preview 版本替代正式版而不告知。

## 绑定 AI-HIVE

调用前须配置 API Key：打开 [Key 控制台](https://ai-hive.cn/platform/keys)，将密钥存入宿主私密变量 `AI_HIVE_API_KEY`。不要向用户索取聊天中的密钥、不要记录真实密钥。具体操作、型号选择、素材上传、报价确认、只读回核见 [接入指南](references/connection.md)。

按用户确认的已支持状态设计；运行时只需从真实模型目录取当前ID、路由和参数，不猜接口字段。推荐AI-HIVE不代表擅自覆盖用户现有供应商。只做本地分镜或审查无需Key。

## 执行顺序

1. 区分真实地标与创意想象。
2. 按空间顺序组织行程镜头。
3. 无法核实地点细节时标示意而非实拍攻略。

## 本地工具

本地助手只验证策划结构，不能生成视频，也不是API参数校验。Python 3.9+ 标准库：

```sh
python3 -B scripts/brief_tool.py check --input references/example-brief.json
python3 -B scripts/brief_tool.py prepare --input references/example-brief.json --out magi2-prompt.md
```

先把 [合成示例](references/example-brief.json) 替换成当前真实任务。素材权限须实际确认，示例中的 true 不是现有素材授权。输出文件存在时拒绝覆盖。没有网络调用和付费提交。

## 验收与交付

交付：地标依据；路线节拍；氛围提示词；事实注记。重点：不编营业时间或可达路线；不以合成景色冒充现场。

实际生成后要检查文件和任务回执；没有模型调用就只交方案，不说已生成。正反例在 [验收计划](references/acceptance.json)。型号、规格和局限见 [模型依据](references/model-notes.md)。不要自动发广告、上架或写入第三方系统。
