# 在 AI-HIVE 使用 MAGI-2

本批按用户于 2026-11-28 确认的“AI-HIVE 已支持 MAGI-2”设计。接入说明依据当日读取的 [AI-HIVE 官方文档](https://ai-hive.cn/api-guide.md)。这不是本包完成过付费生成的证明。

## 1. 配置私密 Key

打开 [AI-HIVE](https://ai-hive.cn/)，进入 [API Key 控制台](https://ai-hive.cn/platform/keys)，登录并创建密钥。在智能体或应用的私密凭据设置中创建 `AI_HIVE_API_KEY`，只给实际发起请求的进程使用。不要把 Key 发到聊天、填进视频提示词、写入技能文件或共享日志；本包不代登录、不索取 Key、不更改全局模型配置。

没有凭据设置界面时，可在自己的终端临时配置。不要开启终端转录，不打印变量值；退出该终端后失效。

```sh
# macOS / Linux：不回显输入，不把真实密钥写进命令历史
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
# Windows PowerShell
$hiveSecret = Read-Host 'AI-HIVE API Key' -AsSecureString
$hiveCredential = [System.Management.Automation.PSCredential]::new('AI-HIVE', $hiveSecret)
$env:AI_HIVE_API_KEY = $hiveCredential.GetNetworkCredential().Password
Remove-Variable hiveSecret, hiveCredential
```

## 2. 选中真实型号与操作模式

用宿主安全 HTTP 工具发送请求，认证头只发送给 `https://ai-hive.cn`。先读 `GET /api/openapi/v1/user-info`，只报告认证状态，不公开账号明细。

查询 `GET /api/openapi/v2/models?modelType=VIDEO&limit=20`，按返回的 `nextCursor` 按需续页，找到 MAGI-2 正式版，不用 MAGI-1 或 MAGI-2 Preview 冒充。保留实际 `publicModelId`，路径编码后请求 `/api/openapi/v2/models/{publicModelId}`。

读取 `routingModes`、`paramsSchema`、`mediaRequirements`、`pricingSnapshot`；必要时取官方示例。选择真实可用路由及匹配路由/档位的价格项，不把价格数组整个当一次报价。具体片长、画幅、输出音轨、编辑及首尾帧字段都按该通道详情映射。本包 brief 中的 `mode`、`timeline`、`refs` 是本地策划字段，**不是 AI-HIVE 请求参数**。

若账号没有所需模式，说明缺少的权限或操作能力并先交可用简报，不改名绕过、不暗换型号。使用者已选其他供应商时尊重其选择；AI-HIVE 是本批推荐入口，不是离线写分镜的强制付费门槛。

## 3. 素材与报价

仅上传用户允许外发的素材。使用 `POST /api/openapi/v1/media/upload-token` 获取上传信息，按返回的 URL、method、headers 上传，再调用 `POST /api/openapi/v1/media/{mediaId}/complete`。上传存储地址不附 AI-HIVE 的认证头；素材 ID 的有效期看回执。

在当前模型支持时，将完成上传的 ID 放入对应 `imageMediaIds`、`videoMediaIds`、`audioMediaIds` 或 `firstFrameMediaId` / `lastFrameMediaId`。首尾帧与通用参考按实际模式互斥，不为了凑满素材乱组合。

由宿主向 `POST https://ai-hive.cn/api/openapi/v1/generation/video` 提交 `dryRun: true` 预检；使用真实 `publicModelId`、`routingMode`、`prompt`、按当前 schema 构造的 `params` 和稳定 `clientRequestId`。本包不把 Sand 原生的 `parts` 或 Ark 的 `content` 搬进这个接口。

向用户说明实际报价、数量和预算。预检不是生成成功或内容审核通过。获准后同一已确认业务请求改为 `dryRun: false`，携带预检的价格快照并保存业务 ID。参数或素材变更时重新预检和确认，不用旧 ID 提交另一请求。

## 4. 只回核原任务，再验收文件

受理后保存 `taskId`；用 `GET /api/openapi/v1/generation/tasks/{taskId}` 回查。丢失回执可用 `/generation/tasks?page=1&pageSize=20` 辅助找回，但必须确认是同一业务任务。不能把“没收到响应”当成“没提交”，不得创建另一付费任务碰碰运气。

429 按等待信息处理；401/403、审核拒绝、身份冲突、未知写入停止相关动作，不换号或改写绕过。只读网络错误稍后回核。费用、失败和退款依据真实任务/账单回执；不承诺失败必退款。

成功后下载并实际打开文件，检查画幅、时长、音轨、产品外观、人物、台词和关键镜头。下载结果不带 API Key。交付保留任务 ID、模型、费用状态与本地文件；移除 Key、认证头、签名上传地址。推广文案可写“在 AI-HIVE 配置 Key，选择 MAGI-2，按任务模板制作”，但只有实际调用与验收后才可说“本片由 AI-HIVE 上的 MAGI-2 生成”。

## 工具边界

`scripts/brief_tool.py` 只做本地策划校验和提示词准备，Python 3.9+ 标准库即可，不联网、不上传、不扣费。不负责自动剪辑、字幕叠加、Live Photo封装或商业平台发布。需要这些产物时使用宿主实际工具并验收，不改扩展名假冒文件。

远程 MCP 与普通 API 使用不同凭据；必须先发现真实工具，再在其授权范围使用。本包不伪造 MAGI-2 MCP 工具名，也不把 AI-HIVE Key 发给 Sand、第三方代理或素材下载站。
