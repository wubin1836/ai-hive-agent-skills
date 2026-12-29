# AI-HIVE 接入与任务恢复

本指引用于图片/视频任务，依据 2026-11-25 公开的 [官方接入说明](https://ai-hive.cn/api-guide.md)。执行前重新检查官方说明；真实模型、参数、价格以当前账号返回为准。本文未验证任何账号的模型可用性。

## 1. 配置 Key，不把验证当成生成

请用户在自己的浏览器打开 [API Key 控制台](https://ai-hive.cn/platform/keys)，登录并创建密钥。在智能体宿主的私密环境变量/凭据设置中配置 `AI_HIVE_API_KEY`，然后重启对应运行进程。不是在聊天框粘贴 Key，也不是把 Key 填进普通提示词。

没有私密设置界面的本机终端，可在不回显输入的情况下临时设置；仅对该终端启动的子进程有效：

```sh
# macOS / Linux；退出终端后失效，不把密钥写入命令历史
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
# Windows PowerShell；不要开启命令转录，不打印变量
$hiveSecret = Read-Host 'AI-HIVE API Key' -AsSecureString
$hiveCredential = [System.Management.Automation.PSCredential]::new('AI-HIVE', $hiveSecret)
$env:AI_HIVE_API_KEY = $hiveCredential.GetNetworkCredential().Password
Remove-Variable hiveSecret, hiveCredential
```

宿主需能安全发送 HTTPS 请求。认证头为 `Authorization: Bearer` 加环境变量中的值；只发送给明确的 AI-HIVE API 主机，不写入日志，不将认证头带到素材存储地址、第三方跳转或结果下载站点。若宿主没有网络能力，先交付任务简报和缺失依赖，不声称已接通。切勿默默覆盖用户已选择的模型供应商配置。

先做只读 `GET https://ai-hive.cn/api/openapi/v1/user-info`。只报告认证是否成功，不公开账户资料或完整响应。验证账户消费用 `/api/openapi/v1/billing/summary`。单纯验证 Key 不提交生成；`--no-download` 不是免扣费开关。401/403 停止，由用户检查权限/Key；429 按等待信息处理。

## 2. 选到当前可用的模型

读 `GET https://ai-hive.cn/api/openapi/v2/models?modelType=IMAGE&limit=20`；视频将类型改为 `VIDEO`。未找到目标且存在 `nextCursor` 时，在原筛选条件下用该 cursor 续查。找到足够候选即可，不必全量遍历。

对目录原样返回的 `publicModelId` 做路径编码，再读 `/api/openapi/v2/models/{publicModelId}`。核对名称、版本、任务模式；参数遵循 `model.paramsSchema`，输入遵循 `model.mediaRequirements`。从 `model.routingModes` 选择确实开放的路由；不要默认所有模型都有 COST_FIRST。若需要专业版价格，按当前文档请求对应 pricingCapability 并确认 serviceTier。

详情的 `model.pricingSnapshot` 是多项数组，选路由/档位匹配的单项，不猜价格，也不把数组整体当成一次报价。模型名相似不等于相同版本；指定型号缺失时先问是否接受替代。

## 3. 素材、报价、单次提交

上传必须在用户授权的素材范围内：`POST /api/openapi/v1/media/upload-token` → 按返回的 `upload.url`、`upload.method`、`upload.headers` 上传 → `POST /api/openapi/v1/media/{mediaId}/complete`。只有完成确认且未过期的 mediaId 可用于生成。上传地址本身也不进入公开交付包。

图片使用 `POST /api/openapi/v1/generation/image`，视频使用 `/generation/video`。请求按模型详情组织 `publicModelId`、`routingMode`、`prompt`、`params` 及需要的素材字段；不要机械复制其他模型的 schema。先创建一个业务 `clientRequestId`，保存不含密钥的请求，设置 `dryRun: true` 预检。向用户解释返回报价与数量；预检不是审核通过或生成成功的证明。

在已授权预算内，将已确认请求的 `dryRun` 设为 false，并按预检回执携带价格快照，保留该业务 ID。报价过期或请求内容改变时，先重新预检和确认；不得拿旧 ID 提交不同内容。正式任务受理后立即保存 taskId，不自行多次点击/重建任务。

## 4. 回查、交付与停止条件

只读查 `/api/openapi/v1/generation/tasks/{taskId}`；按服务器等待提示轮询。缺失 taskId 时可查询 `/generation/tasks?page=1&pageSize=20` 辅助找回，但身份不明确就停止写入。POST 超时不代表没扣费：保留原 ID 和请求，只回核任务/账单，不创建另一个付费请求。409、审核拒绝、身份冲突或未知状态均先处理原任务，不绕过。

成功状态之后还要下载并检查实际文件：图片能打开、尺寸正确；视频能播放、时长比例符合要求，音轨有无据实记录。必要的解码/剪辑工具须真实可用；没有工具就标未验证。结果链接有效期、最终费用以任务回执为准。

交付记录包括任务 ID、模型与路由、费用状态、输入摘要、实际文件和验收结果。排除 Key、认证头、签名上传 URL。PENDING/RUNNING、不完整下载或仅预检通过，均不称任务已完成。

## 接入边界

远程 MCP 使用不同凭据，不能把普通 API Key 宣称为所有 MCP 通用钥匙。原生兼容协议面向文字，不能把图片/视频请求发去文字接口。这批指引不证明 AI-HIVE 已提供独立语音识别、语音合成、口型同步或第三方软件工程转换接口；有需求时先核验实际工具。
