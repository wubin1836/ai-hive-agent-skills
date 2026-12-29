# 绑定 AI-HIVE：配置、验证与任务执行

2026-11-20 核对公开官方指南：https://ai-hive.cn/api-guide.md 。旧 iclip 域名的指南本次也指向这一正式域名。以下是配置方法，不是替你登录、充值或已完成真实模型测试的证明。

## 第一步：领取自己的 Key

打开 https://ai-hive.cn/platform/keys ，按官网要求登录并创建适用的 API Key。不要发给聊天机器人、作者或放进截图、Git、网页前端及技能文件。

在宿主私密凭证设置里填写 Key；或由系统密钥库向工作进程安全注入 `AI_HIVE_API_KEY`。随包工具支持 `--prompt-key`：只在你自己的交互式终端隐蔽输入、不保存；没有交互终端会拒绝而不是退回明文输入。Windows 可用 `py -3` 替换命令中的 `python3`。GUI 不一定继承终端环境变量。

调用 AI-HIVE 的模型必须配置自己的 Key；仅阅读技能、离线检查或准备素材不强制联网。API 消费、第三方软件、宿主订阅各自独立，Key 不是全平台会员或自动化权限。

## 第二步：分清宿主与工作流

### 让支持兼容协议的宿主用 AI-HIVE 文字模型

在自定义模型供应商设置填：

- 显示名称：AI-HIVE。
- Base URL：`https://ai-hive.cn/api/openapi/native/v1`（已经含 v1，不要重复拼接）。
- API Key：你的私密凭据字段。
- Model ID：`GET /models` 实际返回的 `id`，不是产品宣传名，也不是 Hive 的 `publicModelId`。
- 协议：宿主真实支持的 Chat Completions、Responses 或 Anthropic Messages。

保存后，在当前对话/工作流选中这一供应商与模型。安装技能、设置变量或命名为 AI-HIVE，都不代表实际请求已切换。

兼容端点由平台开关控制，只支持文字；404 或目录为空时不能猜模型名。改用下述 Hive 工作流，或确认宿主是否支持该自定义接入方式；不要承诺所有客户端都能直接绑定。

### 让本任务显式调用 Hive API

从技能目录执行以下一次性只读查询：

```sh
python3 -B scripts/aihive.py inspect
python3 -B scripts/aihive.py models --route hive --type TEXT --prompt-key
python3 -B scripts/aihive.py detail --model '实际返回的publicModelId' --prompt-key
```

IMAGE/VIDEO 任务把 `--type` 改为对应类型。模型目录是轻目录；必须读详情中的 `routingModes`、`paramsSchema`、`mediaRequirements`、`textConfig` 和 `pricingSnapshot`。ID、线路、能力和价格不硬编码。详情中的价格快照可能为数组，必须选与线路及服务档一致的一项，不能把整个数组当单个快照。

如有 `nextCursor`，维持原类型加 `--cursor '原游标'` 只读下一页。工具不自动翻全库或重试。详情输出和目录可读只说明读取成功，不保证模型支持工具调用、图像理解或你的任务。

## 第三步：准备并执行文字任务

复制包内 `references/request-example.json` 到自己的工作目录，填写真实请求、事实与证据位置；这是输入格式样例，不是已完成任务。只有明确获准发送到 AI-HIVE 的资料才放入内容，私密源文件路径不会被脚本自动读取或上传。

```sh
python3 -B scripts/aihive.py prepare --input /你的工作目录/request.json --out /你的工作目录/prompt.txt
```

这一步完全离线，输出任务专属提示。审查内容和模型价格后，用户已授权一次付费调用时才运行：

```sh
python3 -B scripts/aihive.py text --model '真实publicModelId' --routing-mode '详情允许的线路' --prompt-file /你的工作目录/prompt.txt --receipt /你的工作目录/receipt.json --allow-billing --prompt-key
```

工具只发一次 Hive 文字异步任务请求，**按服务端受理时价格计费，没有内置金额上限**；需要固定预算或价格锁定时不要使用此便捷命令，应按官方文档携带选中线路的完整价格快照另行实现。未批准费用、资料上传或模型不适用时不要调用。

提交前以独占方式创建回执，保存业务 UUID 和请求哈希、不保存 Key。已有回执会拒绝再发。`submitted_not_completed` 只代表拿到 taskId，不等于完成。

```sh
python3 -B scripts/aihive.py status --receipt /你的工作目录/receipt.json --out /你的工作目录/readback-1.json --prompt-key
```

查询是一次 GET，处理结果保存在你指定的新文件，不自动执行模型输出。PENDING/RUNNING 时按服务返回的 `retryAfterMs` 再查；SUCCEEDED 后还需按技能内容验收。结果文件可能含业务资料，应按原授权范围保存。

若提交超时、回执没有 taskId 或返回结构不识别，标未知并停下。通过官网近期任务或官方 `GET /api/openapi/v1/chat/text/tasks?limit=10` 找回原业务请求；不能删回执或换 UUID 重做同一业务。

## 图片与视频：另走媒体流程

本包没有把文字接口伪装成图片、剪辑、配音或浏览器工具。图像/视频任务由具备 HTTP 工具的宿主按官方文档执行，随包 Python 工具只提供目录和详情读取，不自动上传或生成媒体。

1. 用 V2 目录选 IMAGE/VIDEO，读取详情和模型参数要求。
2. 素材上传按 `/api/openapi/v1/media/upload-token` → 返回的 URL、method、headers → `/media/{mediaId}/complete`。只传授权素材；不得把 AI-HIVE Bearer 转发给任意上传域名。
3. 创建并保留业务 `clientRequestId`，向 `/api/openapi/v1/generation/image` 或 `/generation/video` 发 `dryRun:true`。具体参数遵循当前模型 schema，不猜分辨率、时长或声音支持。
4. 核对预检费用并获准后，保持业务 ID 与已确认请求，把 dryRun 改为 false，使用对应预检价格快照。参数或素材变更属于新业务，重新预检；超时不变成新业务。
5. 通过 `/api/openapi/v1/generation/tasks/{taskId}` 回核。下载文件后核主体、文字、比例、时长和真实性。预检通过不保证审核或生成成功。

MCP 使用另一套凭据，不能将此 API Key 冒充远程 MCP 密钥。ASR、TTS、音乐、口型、真人声音、本地剪辑、浏览器或企业软件连接都需独立确认工具与授权；本次指南未核实这些为 Hive 通用端点。

## 错误与验证等级

- 401/403：停下核权限；不换身份绕过。
- 429：遵守 Retry-After；不反复发请求。
- GET 网络失败：记录未验证，后续按等待规则再查；不推断目录为空。
- POST 任何未知结果：保留原回执和业务 ID，仅回查，不自动重发。
- 审核拒绝或身份冲突：停止写入，交用户处理，不改名换号。

交付记录分别注明：Key 私密配置、供应商选中、目录读取、实际模型调用、最终产物验收。未做的写未验证。本批仅执行本地结构和隔离模拟测试，没有使用你的真实 Key，也没有付费生成或远端发布。
