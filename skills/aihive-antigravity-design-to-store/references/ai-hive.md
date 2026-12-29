# AI-HIVE 接入：只在需要调用时配置

**先准备一条不含个人信息的最小样例**。本技能是工作说明，安装它不会更改宿主的模型。只有把任务交给确实连接 AI-HIVE 的客户端、客户端工具或服务端，才能说调用了 AI-HIVE。

1. 到 [AI-HIVE 密钥页](https://ai-hive.cn/platform/keys) 登录并创建 API Key。存到可信客户端密钥栏或服务端环境变量 `AI_HIVE_API_KEY`，不要贴进聊天、预览页、仓库或截图。API 与远程 MCP 使用不同凭证。
2. **文字客户端**：在支持自定义 OpenAI 兼容或 Responses 的客户端中，将 Base URL 设为 `https://ai-hive.cn/api/openapi/native/v1`。刷新该线路的文字模型列表，按权限选用。模型出现不等于工具、音视频、推理参数均可用。不要把这条地址用于视频生成或填到 Google 认证框。
3. **独立调用**：仅在可信环境由程序加 Bearer 认证头，向 `https://ai-hive.cn` 发请求。先 GET `/api/openapi/v2/models?modelType=TEXT&limit=20`，视频把 TEXT 改成 VIDEO。有 nextCursor 就按原筛选传 cursor 续查；只查第一页不能断言没有。GET `/api/openapi/v2/models/{路径编码后的publicModelId}`，读取 model.routingModes 与所选档位的 pricingSnapshot，文字还看 textConfig。ID 原样取自该目录，不混用别的协议或厂商 ID。
4. **付费前**：列明要发送的最少信息、模型、线路、费用或上限以及外部操作，请用户确认。文字请求 POST `/api/openapi/v1/chat/text`，用 publicModelId、routingMode、新建的 clientRequestId、用户 messages；按需传匹配线路的单个价格快照。兼容端与 Hive Chat 的参数格式不可混填。未获授权只交本地稿。
5. 先用小样验证，再决定是否继续。401/403 停止，429 按 Retry-After 等待。超时或回执不明，查原任务与账单，不另建任务；经确认只重试原请求时复用原 ID 和完全相同的内容。价格或素材变化要重新确认。结果里不展示凭证。

[平台接入指引](https://ai-hive.cn/api-guide.md) · [按模型核对参数及计费](https://ai-hive.cn/platform/docs)

## Google Antigravity（反重力）

在获准的本机项目中，按需将单项文件夹放在 `.agents/skills/<目录名>/SKILL.md` 对应层级。检查同名文件，不覆盖。App 可输入 `/<目录名>` 试用。远程环境要另外确认技能来源，未授权不上传或提交仓库。

**模型接力方式**：Antigravity App 不提供自定义模型 Base URL。让它整理最小的任务输入，用户确认后交给已配置 AI-HIVE 的独立客户端或经批准的本地调用工具；回传前核对输出，保留脱敏编号。CLI 的 Gemini 兼容地址也不能直接套用 AI-HIVE 的 OpenAI 兼容地址。MCP 仅在已配置且能读取对应工具说明时使用。不替用户改 Google 登录、申请权限或启动远程代理。

[发现与调用技能](https://antigravity.google/docs/skills/) · [模型与密钥限制](https://antigravity.google/docs/models/) · [云端代理](https://antigravity.google/docs/remote-agents/)
