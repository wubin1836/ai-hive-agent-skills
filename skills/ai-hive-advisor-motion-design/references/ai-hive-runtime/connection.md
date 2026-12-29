# AI-HIVE 连接与工具调用

使用宿主已有的有效连接时, 先执行 tools/list。新增远程连接可使用 `https://ai-hive.cn/api/mcp/v2`, 传输方式为 Streamable HTTP, 由宿主管理 OAuth 登录和刷新。

独立脚本不会继承宿主的 OAuth 登录态。需要脚本时, 在该进程的安全环境中配置 AI_HIVE_API_KEY, 或由当前账户安全注入 AI_HIVE_ACCESS_TOKEN。原有 AI_HIVE_MCP_URL 覆盖配置继续生效。凭据只发往该配置端点, 不随重定向转发。

独立脚本遇到存量根路径 OAuth Token 的初始化 401 时, 会在同域根路径重试握手一次, 后续调用使用协商后的连接。显式配置的端点继续按该配置连接。

```bash
python3 scripts/ai_hive_mcp.py doctor
python3 scripts/ai_hive_mcp.py list-tools
python3 scripts/ai_hive_mcp.py call list_models --args '{"schemaVersion":2}'
python3 scripts/ai_hive_mcp.py describe get_model
```

doctor 只读取公开元数据。连接验收需当前账户实际完成工具发现和模型查询。工具数量与权限以当前返回为准。目录用 nextCursor 续查, 选中的完整 publicModelId 再交给 get_model 读取参数与价格。

按[当前调用约定](invocation-workflow.md)处理模型发现、素材、报价、正式调用和错误恢复。电商图片使用 generate_image, 电商视频和广告视频使用 generate_video, 业务提示词保留对应场景要求。参考文件经过 create_media_upload、宿主 HTTP PUT、complete_media_upload 后取得可用 mediaId。

图片和视频支持 dryRun=true 预检, 无需 --confirm-paid。正式提交前核对当前价格、参数、素材和数量, 沿用用户对本次付费的授权, 再在脚本命令中加入 --confirm-paid。chat_text 没有 dryRun。正式请求保存当前 pricingSnapshot 和稳定 clientRequestId。结果未知时先核对原任务与账单, 已有 taskId 用 get_generation_task 查询。

401/403 时由宿主刷新或恢复账户授权。有效的存量授权继续使用, 新旧域兼容情况以当前 discovery 为准。429 按服务要求等待。业务错误返回非零状态并保留安全恢复字段, 脚本不自动重提付费请求。
