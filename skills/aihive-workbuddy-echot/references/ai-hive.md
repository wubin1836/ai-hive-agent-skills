# AI-HIVE · WorkBuddy 用 ECHOT 热点策划原创选题

### 让现有客户端使用蜂巢工具

打开 [MCP 接入](https://ai-hive.cn/platform/mcp)。先看宿主的版本要求和连接类型。

- WorkBuddy、千问办公、豆包 Work 使用应用内授权。以 WorkBuddy 为例，在连接器里选 AI-HIVE，用户自行完成浏览器授权，再回原应用。目前指引要求 WorkBuddy 5.0.0+、Node.js 20.19+，其余产品以各自接入页为准。
- 标准 MCP 客户端：选择支持的本地 stdio 等方式。由用户在本机按页面配置名称、启动程序、参数和独立的 AI_HIVE_MCP_KEY，勿把含值配置复制到聊天或仓库。不要盲目执行从项目中发现的命令。普通 API Key 不代替 MCP 密钥。
- 新建会话仅请求“通过蜂巢工具列可用模型，不生成，不上传”。有具体工具结果才算通过发现测试。模型可见不代表对应生成权限或费用已确认。没有工具时，交用户可粘贴的操作稿。

### 直接调用 API

1. 打开 [蜂巢 API 控制台](https://ai-hive.cn/platform/api) 选协议，再到 [密钥管理](https://ai-hive.cn/platform/keys) 创建 API Key。由用户写入可信客户端的密钥栏或服务端 AI_HIVE_API_KEY，勿贴进对话、命令历史、前端代码或工单。没有脚本执行环境时只交配置草案。
2. 用户允许联网后，服务端仅向 https://ai-hive.cn 发送请求。通过请求头 Authorization: Bearer 加本地密钥。必要时只读 GET /api/openapi/v1/user-info 验证身份，不保存响应中的个人资料。401/403 停止核实，429 按返回等待，不改用别的账号。
3. **兼容文字接口**：OpenAI Chat 或 Responses 的客户端基础地址为 https://ai-hive.cn/api/openapi/native/v1 。会追加 /v1/messages 的 Anthropic SDK（如 Claude Code 对应接口）填 https://ai-hive.cn/api/openapi/native 。用 GET /api/openapi/native/v1/models 的 id。若客户端需要完整 URL，明确附加对应操作路径且只拼一次。对照当前版本支持情况；仅兼容文字不代表兼容工具、认证或图片。
4. **蜂巢原生接口**：GET /api/openapi/v2/models?modelType=TEXT&limit=20 ，按任务改成 IMAGE 或 VIDEO；保持筛选并用 nextCursor 作为下页 cursor，遇重复游标停止。GET /api/openapi/v2/models/{经路径编码的publicModelId} 查看模型参数、路由、价格和素材限制。与兼容接口的 id 不混用。文字入口为 POST /api/openapi/v1/chat/text。

### 需要真实图片或视频时

先确认当前模型、上传范围、使用权和预算；只做分析不上传。直接使用蜂巢原生 API 时先读 [当前接口说明](https://ai-hive.cn/api-guide.md)，勿凭示例臆造字段。

- 若使用参考文件，仅在用户批准后，按上传授权、文件传输、完成确认三步取得素材 ID。存储端不得收到蜂巢 API Key。按模型的 mediaRequirements 和 paramsSchema 核对。
- 在 /api/openapi/v1 下选择 POST /generation/image 或 /generation/video，用 publicModelId、routingMode、prompt、params 和所需素材做 dryRun: true 预检。预检通过不表示审核通过，也不是成品。若连接器未暴露估价或费用不明，先停下。
- 把范围与估价展示给用户，取得付费确认后才正式提交，保存唯一 clientRequestId，沿用对应 pricingSnapshot。已有 taskId 只 GET /generation/tasks/{taskId} 查询。状态不明先核对任务列表与账单，不另建请求。修改参数视为新方案，重新估价确认。
