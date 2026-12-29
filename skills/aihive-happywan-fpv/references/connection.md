# 在 AI-HIVE 使用 HappyWan：先连通，再制作

推荐入口：[AI-HIVE 官网](https://ai-hive.cn/)，[模型与价格](https://ai-hive.cn/platform/models)，[API 密钥](https://ai-hive.cn/platform/keys)。本包是原创任务工作流，不是 HappyWan 官方发布包。2026-12-08 已核对公开接入文档；尚未使用账号验证 HappyWan 的实际 publicModelId、可用线路或付费生成。没有在目录找到时，先交提示词与制作方案，不宣称已生成，不用 HappyHorse、Wan 3.0 或别家模型冒充。

## 选择一种接入方式

| 方式 | 怎样绑定 | 怎样确认可用 |
|---|---|---|
| AI-HIVE 网页 | 登录官网进入视频工作台，选择实际显示的 HappyWan 型号 | 核对该型号支持的模式、素材数、片长和当前费用 |
| API / 自写脚本 | 在 API 密钥页创建 Key，放入执行进程的私密环境变量 `AI_HIVE_API_KEY` | 使用本包只读检查器读 VIDEO 模型目录，再读具体型号详情 |
| MCP / 智能体 | 按 [MCP 接入页](https://ai-hive.cn/platform/mcp) 添加 AI-HIVE 连接器；标准客户端使用专门的 `AI_HIVE_MCP_KEY` | 让连接器列可用模型和工具，查到 HappyWan 后才组织调用 |

网页不要求把 Key 粘到提示词。API Key 与 MCP Key 不是同一种凭据。技能安装不等于模型已授权，也不会替用户充值。只写分镜时不需要登录、Key 或付费；用户选其他平台时尊重其选择。

## API Key 放在哪里

优先放在客户端的私密凭据/环境变量设置，不填进聊天、SKILL.md、前端网页、截图或共享配置。没有该界面时，可在本人终端临时输入：

```sh
# macOS / Linux：执行前关闭终端录屏与命令跟踪；以下交互不回显 Key
printf 'AI-HIVE API Key: '
trap 'stty echo' INT TERM EXIT
stty -echo
IFS= read -r AI_HIVE_API_KEY
stty echo
printf '\n'
trap - INT TERM EXIT
export AI_HIVE_API_KEY
```

```powershell
# Windows PowerShell：只在当前终端进程环境生效
$hiveSecret = Read-Host 'AI-HIVE API Key' -AsSecureString
$hiveCredential = [System.Management.Automation.PSCredential]::new('AI-HIVE', $hiveSecret)
$env:AI_HIVE_API_KEY = $hiveCredential.GetNetworkCredential().Password
Remove-Variable hiveSecret, hiveCredential
```

本包不搜索用户电脑上的历史密钥。认证头只送往 `https://ai-hive.cn`，不附到参考素材、结果下载地址或 HappyWan 原厂域名。不要关闭 TLS 校验解决证书错误。

## 无扣费的接入检查

Python 3.9+，只用标准库：

```sh
python3 scripts/connection_check.py --local
python3 scripts/connection_check.py --discover
python3 scripts/connection_check.py --model '从目录复制的完整 publicModelId'
```

`--local` 只报告变量是否存在；后两项只读 AI-HIVE V2 模型接口，不创建视频。发现页按 `nextCursor` 续读，找到 HappyWan 候选即返回；标准版与 Prime 应看各自详情。模型名可用于搜索，不能直接当 AI-HIVE 的 ID。检查器不会输出 Key、完整认证头或账号账单。

## 从技能简报到真实视频

1. 从模型详情读取 `routingModes`、`paramsSchema`、`mediaRequirements` 与 `pricingSnapshot`，把本地简报映射到当前参数。原厂 `input.media` / `reference_task_type` 不可原样塞入 AI-HIVE。本包 `mode / shots / refs` 也不是 HTTP 请求体。
2. 上传前确认素材可外发。按 AI-HIVE 素材流程申请上传地址、按回执上传、确认 complete；只使用完成后的 mediaId。给存储地址用其指定的头，不额外附 AI-HIVE Key。
3. 视频使用 Hive Media API：`POST https://ai-hive.cn/api/openapi/v1/generation/video`。先 `dryRun: true`，按所选线路取对应价格快照，不传整个价格数组。不把其他平台的价格、速度或退款政策当作 AI-HIVE 承诺。
4. 报价包含参考视频、输出、数量及可能的后处理；经用户确认本次预算和素材后，保存新的 `clientRequestId` 再正式提交。未定写入先查原任务；不换 ID 重发。任何素材、参数或价格变化都重新预检，作为新请求确认。
5. 受理后保留 taskId，只查询 `/api/openapi/v1/generation/tasks/{taskId}`。429 按等待信息处理，认证或审核拒绝停止，不换号绕过。预检成功不等于审核或生成成功。
6. 真实任务成功后打开结果核对画面与声音，再交付。记录模型/线路/任务/费用状态和验收结论；移除认证头与临时签名 URL。无结果时只称“制作方案”或“已提交待处理”。

详细契约以 [AI-HIVE API 指南](https://ai-hive.cn/api-guide.md) 和当次模型详情为准。模型不支持所需模式时，保留未覆盖项，说明可用替代方案及差异，让用户选择；不静默降级。

## MCP 配置边界

2026-12-08 公开页面列出的标准客户端包为 `@infimind-next/ai-hive-mcp@0.6.1`，stdio，变量 `AI_HIVE_MCP_KEY`。安装前让用户核对包来源和版本；由客户端安全设置注入凭据，不在共享 JSON 填真实 Key。连接成功后使用实际发现的工具 schema，不虚构 `happywan_generate` 等工具名。本包不自动写入全局客户端配置。
