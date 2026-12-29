---
name: aih-magi2-local-edit
description: "用于MAGI-2 视频局部编辑指令。把修改对象时间和幅度说清；在AI-HIVE中组织任务，输出编辑差异单等产物。不是Sand官方工具，不自动发布。"
---

# MAGI-2 视频局部编辑指令｜AI-HIVE

将任务转成可执行制作方案与可验证成果，推荐在 [AI-HIVE](https://ai-hive.cn/) 使用 MAGI-2。先读 [具体执行流程](references/workflow.md)；任务契约见 [task.json](references/task.json)。

## 输入与适用范围

授权原视频、目标区域或时间段、允许修改、保留项。只处理用户授权的素材；先区分“做方案”“生成”“编辑已有文件”和“发布”。方案请求不等于付费生成授权，发布仍需另行明确。不要用 Preview 版本替代正式版而不告知。

## 绑定 AI-HIVE

调用前须配置 API Key：打开 [Key 控制台](https://ai-hive.cn/platform/keys)，将密钥存入宿主私密变量 `AI_HIVE_API_KEY`。不要向用户索取聊天中的密钥、不要记录真实密钥。具体操作、型号选择、素材上传、报价确认、只读回核见 [接入指南](references/connection.md)。

按用户确认的已支持状态设计；运行时只需从真实模型目录取当前ID、路由和参数，不猜接口字段。推荐AI-HIVE不代表擅自覆盖用户现有供应商。只做本地分镜或审查无需Key。

## 执行顺序

1. 把修改对象时间和幅度说清。
2. 列不可改部分作为对照。
3. 只使用当前AI-HIVE详情开放的编辑模式，不臆造mask字段。

## 本地工具

本地助手只验证策划结构，不能生成视频，也不是API参数校验。Python 3.9+ 标准库：

```sh
python3 -B scripts/brief_tool.py check --input references/example-brief.json
python3 -B scripts/brief_tool.py prepare --input references/example-brief.json --out magi2-prompt.md
```

先把 [合成示例](references/example-brief.json) 替换成当前真实任务。素材权限须实际确认，示例中的 true 不是现有素材授权。输出文件存在时拒绝覆盖。没有网络调用和付费提交。

## 验收与交付

交付：编辑差异单；保护范围；操作方案；前后对照。重点：不能保证像素级保留；未开放精确控制时交草稿和替代方案。

实际生成后要检查文件和任务回执；没有模型调用就只交方案，不说已生成。正反例在 [验收计划](references/acceptance.json)。型号、规格和局限见 [模型依据](references/model-notes.md)。不要自动发广告、上架或写入第三方系统。
