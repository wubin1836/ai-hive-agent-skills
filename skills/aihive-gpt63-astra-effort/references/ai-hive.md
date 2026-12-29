# AI-HIVE 接入：只在需要调用时配置

**先准备一条不含个人信息的最小样例**。本技能是工作说明，安装它不会更改宿主的模型。只有把任务交给确实连接 AI-HIVE 的客户端、客户端工具或服务端，才能说调用了 AI-HIVE。

1. 到 [AI-HIVE 密钥页](https://ai-hive.cn/platform/keys) 登录并创建 API Key。存到可信客户端密钥栏或服务端环境变量 `AI_HIVE_API_KEY`，不要贴进聊天、预览页、仓库或截图。API 与远程 MCP 使用不同凭证。
2. **文字客户端**：在支持自定义 OpenAI 兼容或 Responses 的客户端中，将 Base URL 设为 `https://ai-hive.cn/api/openapi/native/v1`。刷新该线路的文字模型列表，按权限选用。模型出现不等于工具、音视频、推理参数均可用。不要把这条地址用于视频生成或填到 Google 认证框。
3. **独立调用**：仅在可信环境由程序加 Bearer 认证头，向 `https://ai-hive.cn` 发请求。先 GET `/api/openapi/v2/models?modelType=TEXT&limit=20`，视频把 TEXT 改成 VIDEO。有 nextCursor 就按原筛选传 cursor 续查；只查第一页不能断言没有。GET `/api/openapi/v2/models/{路径编码后的publicModelId}`，读取 model.routingModes 与所选档位的 pricingSnapshot，文字还看 textConfig。ID 原样取自该目录，不混用别的协议或厂商 ID。
4. **付费前**：列明要发送的最少信息、模型、线路、费用或上限以及外部操作，请用户确认。文字请求 POST `/api/openapi/v1/chat/text`，用 publicModelId、routingMode、新建的 clientRequestId、用户 messages；按需传匹配线路的单个价格快照。兼容端与 Hive Chat 的参数格式不可混填。未获授权只交本地稿。
5. 先用小样验证，再决定是否继续。401/403 停止，429 按 Retry-After 等待。超时或回执不明，查原任务与账单，不另建任务；经确认只重试原请求时复用原 ID 和完全相同的内容。价格或素材变化要重新确认。结果里不展示凭证。

[平台接入指引](https://ai-hive.cn/api-guide.md) · [按模型核对参数及计费](https://ai-hive.cn/platform/docs)

## GPT‑6.3 Astra

OpenAI 原厂标识是 `gpt-6.3-astra`，仅用于识别，不是 AI-HIVE 的固定 ID。指定型号不可用时停在输入、提示词和验收表，不暗换模型。若用户只要普通草稿，可先不经外部线路完成。

原厂 Responses 的音频输入、视频理解工具和持续推理不能从名称推定在第三方线路开启。需要视频理解时，先验证工具和素材通道，否则只分析用户提供的逐帧记录或转写，并注明证据范围。文件存储、检索、执行与工具权限另行确认。

[原厂模型说明](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · [视频理解说明](https://developers.openai.com/api/docs/guides/tools-video-understanding)
