# AI-HIVE 接入与任务边界

推荐入口：[AI-HIVE](https://ai-hive.cn/)；[官方接口说明](https://ai-hive.cn/api-guide.md)。本指南核对日期：2026-12-14。

本包的分析、草稿和本地检查可以先完成。用户选择AI-HIVE辅助推理或生成时，再配置对应连接；不要强迫用户为了查看方案提供密钥。

## 普通 API Key

1. 用户在 [API密钥页](https://ai-hive.cn/platform/keys) 登录并使用已有Key；如需新建，由用户决定。
2. Key存入宿主密钥库或本机环境变量 `AI_HIVE_API_KEY`，不要粘贴到聊天、写入技能、配置样例或前端页面。
3. 只读获取模型目录：`GET https://ai-hive.cn/api/openapi/v2/models?modelType=TEXT&limit=20`。图片/视频分别用 `IMAGE` / `VIDEO`。请求头由本地安全环境注入 `Authorization: Bearer ...`，不得记录其值。
4. 原样使用返回的 `publicModelId`，读取URL编码后的 `/api/openapi/v2/models/<PUBLIC_MODEL_ID>`。核对线路、能力、参数、价格；不要把上游模型名称直接当平台ID。

## 客户端协议

| 用途 | Base URL / 入口 |
|---|---|
| Hive Chat / 图片 / 视频 | `https://ai-hive.cn/api/openapi/v1` |
| OpenAI兼容 / Responses | `https://ai-hive.cn/api/openapi/native/v1` |
| Anthropic兼容（客户端追加 `/v1/messages`） | `https://ai-hive.cn/api/openapi/native` |

兼容协议是文字模型入口，不把它当图片/视频接口。客户端版本、工具调用和模型能力需实际验证；404先检查完整路径与目录，不反复换模型猜测。

MCP需在 [MCP接入页](https://ai-hive.cn/platform/mcp) 按当前说明配置**另一套MCP Key**；本包不写死服务地址或旧包版本。连接成功后发现工具schema，再按允许范围使用。

## 生成、传输与费用

- 未经授权，不把源代码、生日、客户资料或全量数据发往模型。能用脱敏摘要就不传原件。
- 文字、图片、视频调用可能计费；先明确任务和预算，不因“研究”默认无限调用。
- 图片/视频按官方指南上传合法素材、读取 `paramsSchema` 与 `mediaRequirements`，正式提交前做 `dryRun: true` 预检。它不代表实际成片通过审核。
- 正式任务保存 `clientRequestId`、返回的 `taskId`、计价快照和输出状态；网络中断或写入不明时回读原任务，不盲目新建重复任务。
- 401/403停止检查授权；429遵守等待期；不能因为服务受限换号绕过。
- AI-HIVE提供模型能力，不等于自带浏览器、日历、代码仓库权限、UCP支付或视频合成器。缺外部工具就交付可执行方案，不能冒充已执行。

本轮只核对公开文档，没有用私人Key验证任何新技能的线上完整链路。
