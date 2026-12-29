# 把第一条短剧接到 AI-Hive

想先试拍法，复制这句话给装好 Skill 的 Codex。

> 用 $aihive-alien-shop 给我做一条 21 秒的精华短剧。先按内置练习做本地项目，给我看动作、对白、商品什么时候露出来。不要上传或下单。

接入时，先在本机准备 [Node.js](https://nodejs.org/) 20 或更新版。以下命令从解压出来的 aihive-alien-shop 文件夹运行，项目新建在同级目录。安装后让 Codex 用脚本绝对路径，把项目放在你的工作区。仅剪辑才需要 FFmpeg 和 ffprobe。脚本无需安装 npm 依赖。

## 第一步 · 离线试一遍

~~~sh
node --version
node scripts/hive.mjs init ../my-shop 21 serum
node scripts/hive.mjs inspect ../my-shop
~~~

| 想试什么 | init 最后两个参数 | 最重要的一拍 |
|---|---|---|
| 白杯短练习 | 10 cup | 停车位代替杯子转一圈 |
| 白杯 | 21 cup | 老板让他反着再转一次 |
| 精华 | 21 serum | 液滴终于悬住，手机却只拍到座套 |
| 化妆水 | 21 toner | 把起褶的蓝布换成真天空 |
| 腰果 | 21 nuts | 静音后的那声咔嚓 |
| 茶礼盒 | 21 tea | 夸层次太高，收礼的人还在楼下 |
| 炖锅 | 21 pot | 说要量香味，伸碗来取样 |

同一条片从 init 到 fetch 请始终用刚建的目录名。每次新建项目要换一个尚不存在的目录。打开 MP4 看走位，打开两张 JPG 核对角色、商品。白杯用 blocking.mp4 和 cast.jpg，其余练习用 motion.mp4 和 pair.jpg。商品对应各自的英文代号。练习片无声、10 秒，21 秒指令要求重新分配各镜头时长，无法精确约束每一帧。已有自己的成片时，优先换成其中一段获准使用的表演参考。

**换成自己的货** 把商品图拷到项目根目录，比如 jar.png。把 scene.json 的 images 数组第二项改成 jar.png，prompt.txt 的商品名称、颜色、包装、动作、台词一起改掉。若要拍真人，视频和第一张角色图也换成有权使用的写实素材，并同步改掉卡通设定。如果只有产品图，可先用 motion.mp4 和 pair.jpg。别在图片文件名里放电话等私密信息。

**编号规则** videos 里第一段是 @视频1，images 里第一张是 @图片1，第二张是 @图片2。两类各自从 1 开始。脚本仅接收项目目录里的普通 MP4、JPG、JPEG、PNG 文件，文件和指令标签必须一一对应。150 MB 是本地单文件限制，服务端还有各模型自己的限制。替换后再跑 inspect，它不会联网，也不能代替看画面。

## 第二步 · 用你自己的账号查模型

1. 登录 [AI-Hive 密钥管理](https://ai-hive.cn/platform/keys)，为本项目创建 API 密钥。在运行脚本的环境中设置 AI_HIVE_API_KEY。每位学员自己配置，切勿发给老师、粘贴到聊天或写进项目文件。
2. macOS 默认终端 zsh 可在下方第一行执行后再输入密钥，输入内容不回显。若从桌面应用启动 Codex，它可能看不到该终端变量。可在同一终端直接运行脚本，或使用所在应用的安全环境配置。
3. local 只返回是否已配置。models 从当前账号可用的视频目录筛出 Seedance 相关条目，model 查详情。不要拿他人查到的价格或权限套用到自己的账号。

~~~sh
read -rs 'AI_HIVE_API_KEY?在此粘贴密钥并回车（不回显） '
export AI_HIVE_API_KEY
node scripts/hive.mjs local
node scripts/hive.mjs models
node scripts/hive.mjs model public_model_seedance_2_5_r2v_certified
~~~

Windows PowerShell 7 可用下面的命令代替 read 和 export。

~~~powershell
$env:AI_HIVE_API_KEY = Read-Host "输入 AI-Hive 密钥" -MaskInput
~~~

**确认当前模型有视频和图片两种参考输入** 详情的 mediaRequirements 应同时允许 videoMediaIds 和 imageMediaIds。核对数量、时长、横竖比、分辨率、声音、真人授权与线路。练习的初始配置沿用制作时的认证版 Seedance 2.5 参考生视频 ID、COST_FIRST、9:16、720p 和生成声音。具体支持项见 [模型文档](https://ai-hive.cn/platform/docs) 和账号回执。若你的账号没有该模型，使用自己有权限且支持两种参考输入的型号，把 scene.json 的 publicModelId、routingMode、params 一起按模型详情修改。若时长不足，分段改写，不要把缺少参考视频的文生视频交付为做同款。

## 第三步 · 上传素材并获取报价

确认可以将本轮指定的文件和提示词传到服务后再执行。预检会上传媒体，dryRun 不创建生成任务，不能替代内容、人像审核。

~~~sh
node scripts/hive.mjs quote ../my-shop --upload
~~~

检查输出中的模型、线路、时长、参考数量和参数。estimatedHoney 是预计预占蜂蜜，estimateType 为 FIXED_INPUT 或 UPPER_BOUND。quoteId 是脚本给这个输入和报价创建的本地确认号。**看到 taskCreated 为 false 说明还没出片。** 给学员演示时可以停在这里。正式提交前逐段报出费用，列出总预算并核对授权。

## 第四步 · 只在确认后提交一次

下面两处大写占位词要替换成这次预检返回的 quoteId 和用户允许的蜂蜜数字。脚本在提交前核对报价。这是本地预检上限，实际扣费和结算看服务端账单。

~~~sh
node scripts/hive.mjs submit ../my-shop --accept QUOTE_ID --max-honey MAX_HONEY
node scripts/hive.mjs status ../my-shop
~~~

记录 taskId。每次 status 只查一次。任务处理中等待服务提示的时间后再查，成功后再下载。

~~~sh
node scripts/hive.mjs fetch ../my-shop
~~~

检查 ../my-shop/result.mp4，脚本不覆盖同名文件。未知存储域名或结果地址过期时，在 AI-Hive 控制台回查原任务。若显示尚未结算，稍后再查原单。macOS 使用完执行 unset AI_HIVE_API_KEY，PowerShell 执行 Remove-Item Env:AI_HIVE_API_KEY。不要打包项目里的 .hive-*.json、临时地址或原始私密素材。

## 开发者接口顺序

以 [官方接入指南](https://ai-hive.cn/api-guide.md) 和 [OpenAPI 规范](https://ai-hive.cn/api-docs/openapi.yaml) 为准。脚本源码在 [hive.mjs](../scripts/hive.mjs)。以下相对地址统一加 https://ai-hive.cn/api/openapi，API 请求头用 Authorization Bearer 密钥和 JSON 类型。预签名存储上传和结果下载不附加 AI-Hive 的密钥。

| 动作 | 接口与关键字段 |
|---|---|
| 选型 | GET /v2/models?modelType=VIDEO&limit=20 用 nextCursor 继续，GET /v2/models/{publicModelId} 查 model.routingModes、paramsSchema、mediaRequirements |
| 领上传凭证 | 每个文件 POST /v1/media/upload-token，发送 filename、contentType、sizeBytes |
| 上传和确认 | 向 upload.url 使用返回的 method 与 headers 发送二进制，再 POST /v1/media/{mediaId}/complete。素材过期看 expiresAt |
| 预检 | POST /v1/generation/video，发送 publicModelId、routingMode、params、prompt、videoMediaIds、imageMediaIds、dryRun 为 true。核对 readyToGenerate、mediaValidation、resolvedParams 和 pricingSnapshot。estimatedReservationMicros 除以一百万得到预估蜂蜜 |
| 生成 | 同一端点去掉 dryRun，采用预检确认的参数及单项 pricingSnapshot，先保存再携带唯一的 clientRequestId 发起请求 |
| 取回 | GET /v1/generation/tasks/{taskId}，核对 items 第一项的状态与 resultUrl。settlementPending 时等结算，billing.settlementComplete 后看 settledChargeMicros |
| 查漏单 | GET /v1/generation/tasks?page=1&pageSize=20 查询最近记录，结合控制台、提交时间和请求号核对。不能认定是哪一单时请平台协助确认 |

## 遇到报错先判断有没有下单

- 401 或 403 时先核对该终端密钥、账号和模型权限。429 时按 Retry-After 等待。素材不合规、缺少授权则换有权使用的素材。
- 报价超过本地 9 分钟、素材有改动、快照失效时，尚未提交就重新核价。9 分钟是脚本自行采用的有效期。已发起过提交的目录先查原单。
- .hive-quote.json 存预检内容，.hive-sent.json 在发送前保存请求号，.hive-task.json 存平台任务号。请求超时也保留记录，同一目录会拦截重复下单。不要靠删记录或复制新目录来重试。409 时先核对是否用同一编号发了不同内容。
- 断线未拿到任务号，在控制台确认原单后执行 node scripts/hive.mjs status ../my-shop TASK_ID，再按同样方式 fetch。平台不确定是否受理时不要重发。原任务终态失败且结算已核对后，再决定是否按新的预算重做。
- 想要约 90 秒视频，按 [导演手册](director.md) 分场。每段生成后先看片，再决定是否继续下一段，剪辑与验收均在本地。

