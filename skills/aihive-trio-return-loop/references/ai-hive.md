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

## Google Antigravity（反重力）

在获准的本机项目中，按需将单项文件夹放在 `.agents/skills/<目录名>/SKILL.md` 对应层级。检查同名文件，不覆盖。App 可输入 `/<目录名>` 试用。远程环境要另外确认技能来源，未授权不上传或提交仓库。

**模型接力方式**：Antigravity App 不提供自定义模型 Base URL。让它整理最小的任务输入，用户确认后交给已配置 AI-HIVE 的独立客户端或经批准的本地调用工具；回传前核对输出，保留脱敏编号。CLI 的 Gemini 兼容地址也不能直接套用 AI-HIVE 的 OpenAI 兼容地址。MCP 仅在已配置且能读取对应工具说明时使用。不替用户改 Google 登录、申请权限或启动远程代理。

[发现与调用技能](https://antigravity.google/docs/skills/) · [模型与密钥限制](https://antigravity.google/docs/models/) · [云端代理](https://antigravity.google/docs/remote-agents/)

## 可灵 Kling 4.5 Preview

[官方预览版说明](https://kling.ai/release-note/release-notes/Kling_4_5_Preview)列有文生视频、首帧或首尾帧图生视频、3–45 秒整秒时长和 480p 草稿、1080p 成片。以上是产品端参考，不是对第三方线路的承诺。

2026-12-16 检查的 [AI-HIVE 匿名视频目录](https://ai-hive.cn/api/public/models?modelType=VIDEO) 未明确列出 4.5，不能据此判断登录后的权限。先用文字能力整理脚本；如需生成，必须在实时 VIDEO 目录确认准确版本、输入方式、paramsSchema、mediaRequirements 和费用。不把 Kling V4 或 Flash 当成 4.5。缺该型号就保留指令稿，未经同意不切换。

- 获得单独上传许可后，通过 /api/openapi/v1/media/upload-token 取得上传方式，按返回的 URL、method 和 headers 上传；不要将 API 密钥发往存储地址。完成 /api/openapi/v1/media/{mediaId}/complete 后，按模型要求引用素材 ID。
- POST /api/openapi/v1/generation/video，传 publicModelId、routingMode、prompt、按模型要求填写的 params 及必要素材字段，先设 dryRun: true。预检仅给估算，不生成也不证明内容已通过审核。480p Draft 是实际生成，可能收费。
- 展示费用与发送范围，用户同意后才去掉 dryRun 并带新 clientRequestId 和对应 pricingSnapshot。GET /api/openapi/v1/generation/tasks/{taskId} 查结果及费用。样片和定稿分别确认，不能把样片当作已批准成片。
