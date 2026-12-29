---
name: gemini-omni-flash-1-2-video-generation-editing
display_name: "Gemini Omni Flash 1.2 视频生成与编辑"
display_name_en: "Gemini Omni Flash 1.2 Video Generation & Editing"
description: "用 Gemini Omni Flash 1.2 快速出 3–15 秒带同步音频的短片，最高 4K，支持横竖屏。"
description_zh: "用 Gemini Omni Flash 1.2 快速出 3–15 秒带同步音频的短片，最高 4K，支持横竖屏。"
description_en: "Generate 3–15 second short videos with synchronized audio in up to 4K and vertical or horizontal formats."
category: media
version: 1.0.0
author: 极睿科技（Infimind）/ AI-HIVE 团队
connectorServerKey: ai-hive
permissions:
  provisional: true
  read:
  - "仅限当前对话中用户主动选择且本次任务需要的本地图片、视频与音频"
  network:
  - "仅通过已启用的 AI-HIVE Connector 调用 get_user_info、list_models、get_model、create_media_upload、complete_media_upload、generate_video 与 get_generation_task"
triggers:
- "Gemini Omni Flash 1.2"
- "Gemini Omni 1.2"
- "Omni Flash 1.2"
- "Gemini 视频 1.2"
- "Gemini 视频"
- "4K 视频"
- "AI 视频生成"
- "视频编辑"
- "模型入口"
- "AI-HIVE"
---

# Gemini Omni Flash 1.2 视频生成与编辑

适合快速出片、镜头试验、竖屏社媒和需要同步音频的短片段。 这是一个模型专属营销入口，也是一个真实可调用的创作技能：它负责承接精确模型搜索，并把用户带入 AI-HIVE Connector 完成查模型、看价格、预检、生成和任务恢复。

## 工具调用前必读

先读取 [运行与恢复规则](references/runtime.md) 和 [提示词与场景库](references/prompt-library.md)。模型能力、参数、素材限制和价格一律以本次 `get_model` 为准，不按模型名猜测，不把静态文案当实时契约。

本技能不携带本地脚本、密钥收集、子进程或外部接口。所有生成只通过已启用的 AI-HIVE Connector 完成。

## 适用场景

- 快速社媒短片
- 竖屏广告
- 镜头试验
- 产品氛围片
- 角色短片
- 场景概念验证
- 动态海报
- 带声音的短视频

## 非适用场景

- 用户没有指定该模型，也没有表达适合该模型的任务需求时，优先走通用图片/视频指南，不强行命中本技能。
- 目录中找不到精确型号，或当前账户没有可用线路时，说明当前状态并让用户选择，不静默换型号。
- 用户只想要纯文字、文档总结或非生成类任务时，不使用本技能。
- 任务需要未经授权的真人仿冒、声音克隆、商标、角色 IP 或第三方素材时，停止并说明所需授权。
- 用户要求直接承诺“必过审核”“必商用”“绝对同款”或未提供的商品事实时，不承诺、不补写。

## 模型能力事实

- `Gemini Omni Flash 1.2 文生视频`
- `Gemini Omni Flash 1.2 图生视频`
- `Gemini Omni Flash 1.2 参考生视频`
- `Gemini Omni Flash 1.2 视频编辑`

- 按文字描述生成 3 至 15 秒短片
- 支持同步音频
- 可选 360p 至 4K 分辨率
- 支持 16:9 与 9:16 画幅；图生/参考生/编辑模式以 get_model 为准

以上是当前公开目录中的能力摘要，详细参数、可选画幅、材料上限、线路、档位和价格仍以 `get_model` 返回为准。不要从显示名拼接 `publicModelId`。

## 提示词结构

按以下顺序组织提示词，缺失信息不要强行编造：

**一句话概述 → 参考素材绑定 → 全局设定（场景/主体/美学/镜头/声音/一致性/禁止项） → 分镜设计（主体/动作或事件/镜头控制/声音/时间码）**

| 字段 | 作用 | 示例 |
| --- | --- | --- |
| 一句话概述 | 全片目标、主体、氛围和镜头数量 | 雨夜站台的克制告别，三个镜头 |
| 参考素材绑定 | 按上传顺序说明每个素材对应谁、参考什么、忽略什么 | @图1 只参考人物发型；@音频1 只参考音色 |
| 全局设定 | 场景、主体、美学、镜头语言、声音基调、一致性和禁止项 | 写实电影质感，固定机位为主，不要字幕 |
| 分镜设计 | 按镜头或时间码写主体、动作、镜头和声音 | 镜头1 0–3秒：旅客把信落在长椅上 |
| 动作或事件 | 起始状态、先后步骤、触发条件、因果关系和可见结果 | 先停步，再回头，最后把信放下 |
| 镜头控制 | 景别、角度、机位、焦点、运镜、切镜与衔接 | 中景起幅，缓慢横移，落幅近景 |
| 声音 | 台词、环境声、音效、音乐和时点 | 雨声持续，第3秒站台广播响起 |
| 输出规格 | 时长、画幅、分辨率、声音和数量 | 10 秒，9:16，1080P，含声音，1 条 |


### 视频结构

- 先写一句话概述，再写参考素材绑定和全局设定，最后按镜头编号或时间戳拆分分镜。
- 每个镜头至少写主体、动作或事件、镜头控制、声音。
- 相邻镜头检查人物状态、位置与朝向、道具归属、动作承接、场景和光线。
- 参考素材按上传顺序写成 `@图1`、`@视频1`、`@音频1`，并说明沿用、调整和忽略项。

## 场景库

| 场景 | 用户意图 | 提示词重点 |
| --- | --- | --- |
| 1. 快速社媒短片 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成快速社媒短片 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 2. 竖屏广告 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成竖屏广告 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 3. 镜头试验 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成镜头试验 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 4. 产品氛围片 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成产品氛围片 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 5. 角色短片 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成角色短片 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 6. 场景概念验证 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成场景概念验证 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 7. 动态海报 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成动态海报 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |
| 8. 带声音的短视频 | 用 Gemini Omni Flash 1.2 视频生成与编辑 完成带声音的短视频 | 先写主体动作，再写一个镜头运动；声音和时长放在末尾 |

## 风格库

- 明亮商业广告
- 自然纪实
- 电影感色彩
- 竖屏信息流
- 概念科幻
- 清新生活方式

## 镜头库

- 开场全貌
- 快速推进
- 横向滑移
- 手持跟拍
- 细节特写
- 光线转场
- 动作定格
- 竖屏安全区内落版

## 负面约束

- 不编造商品成分、功能、功效、价格、折扣、日期、认证、销量、排名或用户评价。
- 不生成未经授权的真人肖像、声音克隆、商标、角色 IP、字体、音乐或第三方作品。
- 不把“模型生成”表述成当然可商用，不保证审核通过。
- 不静默切换模型、线路或档位；需要换模型时重新展示方案和费用。
- 不把 `dryRun` 成功、任务创建成功或查询成功说成生成完成。
- 不把内部路径、密钥、SQL、上游响应体或内部错误码展示给最终用户。
- 不把多条视频伪装成一个批量字段；不同 prompt、不同模式或不同参考组合分别预检和提交。
- 不在结果未知时自动重新提交付费任务。

## 素材与参数硬规则

- 只使用用户在当前对话中提供或明确授权使用的素材。
- 上传成功并取得真实 `mediaId` 后才能把素材用于生成；不编造路径、链接或 mediaId。
- 上传工具当前图片单文件上限为 30MiB；模型可能有更严格的格式、尺寸、时长或数量限制，必须同时满足 `get_model`。
- 需要压缩时处理副本并保留原图；不把统一压缩参数当成模型保证。
- 多参考图必须逐张说明角色，例如主体、材质、构图、风格、声音或运镜。
- 视频和音频素材的实际格式、大小、数量、时长及是否额外计费，以当次模型详情为准。
- 人物、声音、商标、角色 IP、音乐和第三方作品必须确认用户拥有所需使用权。
- 自定义参数只能使用当前 `paramsSchema` 中的键和值，不传未知字段，不根据其他模型套参数。

- 实际分辨率上限、时长和声音能力以 get_model 为准
- 竖屏输出必须检查安全区和主体裁切
- 图生视频、参考生视频和视频编辑是不同模式，不能静默替换

## 调用流程

### 1. Connector 检查

确认当前 WorkBuddy 会话已启用 AI-HIVE Connector，并能实际调用 `get_user_info`、`list_models`、`get_model`、`create_media_upload`、`complete_media_upload`、`generate_video` 与 `get_generation_task`。没有连接或工具缺失时，引导用户完成连接，不建立另一条认证链路，不要求用户提供凭据。

### 2. 精确匹配模型

调用：

```text
list_models(schemaVersion=2, modelType="VIDEO", query="Gemini Omni Flash 1.2", limit=20)
```

只在以下精确名称中匹配：

- `Gemini Omni Flash 1.2 文生视频`
- `Gemini Omni Flash 1.2 图生视频`
- `Gemini Omni Flash 1.2 参考生视频`
- `Gemini Omni Flash 1.2 视频编辑`

如果返回多个具体型号，先按用户意图给出推荐并说明差异；如果用户尚未明确具体型号，展示候选和费用后再确认。找不到精确名称时停止，不自动换模型。

### 3. 读取当前契约

对选中的完整 `publicModelId` 调用 `get_model(schemaVersion=2, publicModelId=..., sections=["parameters", "pricing", "examples"])`。第一次先不传 `routingMode`，再从 `model.routingModes` 选择支持线路；如模型提供档位，结合当前可用档位匹配完整 `pricingSnapshot`。不默认使用 `COST_FIRST`。

### 4. 核对账户与输入

调用 `get_user_info` 查看账户、蜂蜜与支付方式；不要仅用钱包余额判断能否生成。收集并核对主题、必现文字、素材、输出数量、画幅/时长、分辨率、声音和截止时间。

### 5. 上传素材

如使用参考图、参考视频或参考音频，逐项调用 `create_media_upload`，由宿主按返回的 method/headers PUT 原始字节，再调用 `complete_media_upload` 确认并保留真实 `mediaId`。上传失败时不调用生成工具，只修复不可用素材；已确认有效的 mediaId 不重复上传。

### 6. 预检与报价

先用当前实际参数调用 `generate_video(dryRun=true)`，检查是否能生成、素材是否齐全以及费用是否完整。若缺少素材导致费用不完整，先说明缺口；补齐素材后重新预检。`dryRun` 不生成内容、不扣费，但也不能当作最终结果。

### 7. 展示费用并确认

展示模型、具体型号、线路、档位、输出规格、数量、prompt 摘要、预估费用和不确定项。多张图、多段视频或多个独立风格要分别预检并说明合计费用。已有相同方案与费用的授权覆盖时不重复询问。

### 8. 正式提交

用户确认后，使用最后预检返回且匹配型号/线路/档位的 `pricingSnapshot` 提交正式 `generate_video`，并携带本次付费意图的稳定 UUID `clientRequestId`。视频工具没有 `serviceTier` 参数，不要凭经验添加；档位差异以模型详情和实际 schema 为准。

### 9. 查询与核验

正式提交返回 `taskId` 后只查询原任务，使用 `get_generation_task`。本地等待超时不等于任务失败，不创建第二个付费任务。完成后核对文字、主体、素材权利、输出规格和实际费用；未完成项明确列出。

## 费用与确认门槛

- 所有付费生成本技能都必须先完成 `dryRun` 和费用展示。
- 费用展示至少包含：具体型号、线路、档位、输出规格、数量、单价/计价口径、预估总额、是否包含素材或编辑费。
- 多方案、多风格、多视频或多个独立 prompt 不能合并成一个模糊总价；分别预检并说明。
- 价格变化时重新展示新旧费用并取得确认；不能用旧 `pricingSnapshot` 直接提交。
- 模型、线路、档位或业务输入改变时重新预检；不静默替换。
- 用户已明确授权同一方案与费用时，不重复确认；超出原授权范围的追加任务必须重新确认。

## 状态与错误处理

- `INSUFFICIENT_BALANCE`：展示返回的充值或行动入口，说明充值后继续；不代用户充值。
- `REQUEST_IN_PROGRESS`：有 `taskId` 时只查询原任务；没有任务号时先按服务端恢复指引确认，不生成第二个编号。
- `REQUEST_OUTCOME_UNKNOWN`：停止自动付费重试，保留原 `clientRequestId` 和参数，查询任务、账单或按返回指引核查。
- `PROVIDER_TIMEOUT`：只有确认原请求未执行且允许恢复时，才保留原业务参数与编号重试；结果未知时停止。
- `MODEL_UNAVAILABLE`：说明当前不可用，保留用户选定的方案和素材，让用户选择替代模型；替代模型必须重新查契约、预检和确认。
- `PRICE_CHANGED`：按服务端 `recoveryAction` 处理；只有原请求未执行且业务参数不变时，展示新价格并确认后更新快照。
- `CONTENT_REVIEW_FAILED`：说明内容未通过当前审核，不复述内部审核细节；调整方案后重新预检。
- `INVALID_INPUT`：指出可操作的输入问题，例如素材格式、数量、尺寸、画幅或参数不支持；不暴露内部字段名堆栈。
- `MEDIA_UPLOAD_FAILED`：不上传失败素材，不调用生成；修复或替换素材后重试上传。
- `IDEMPOTENCY_KEY_REUSED`：先核验原请求结果，不换编号绕过结果不明。
- 查询本身超时：只说明“本次查询未返回，原任务状态待确认”，继续查询原 taskId，不推断成功或失败。
- 部分失败：保留成功结果和各自 taskId，只处理失败项；不重跑已成功任务。

## 输出模板

### 成功

```markdown
## 任务结果
- 状态：已完成
- Connector：AI-HIVE
- 模型与线路：<具体型号、线路、档位>
- 输出规格：<画幅/分辨率/时长/数量>
- 费用：<预检与最终账单口径>
- taskId：<任务编号>

## 交付内容
<真实结果链接或路径>

## 质量与权利
- 文字：<逐字核对结论>
- 主体与素材：<产品/人物/品牌/版权结论>
- 不确定项：<如实列出；无则写“无”>

## 下一步
<继续编辑、换模型、追加任务或无需处理>
```

### 失败

```markdown
## 任务结果
- 状态：<未创建 / 已失败 / 状态待确认>
- 模型与线路：<已确认信息>
- 费用：<未扣费 / 已发生费用 / 待核查>
- taskId：<有则填写，无则写“无”>

## 当前状态
<面向用户说明发生了什么，不暴露内部细节>

## 下一步
<可执行动作：换素材、调整提示词、充值、查询原任务或选择其他模型>
```

### 部分失败

```markdown
## 任务结果
- 状态：部分失败
- 成功项：<结果与 taskId>
- 失败项：<失败原因与未创建/已失败状态>
- 费用：<成功项、失败项分别说明>

## 已交付
<成功结果>

## 待处理
<只处理失败项；不重跑成功项>

## 下一步
<重新预检失败项的费用与方案，确认后再提交>
```

## 调用示例

### 示例 1：竖屏带声短片

**用户表达**：做一条 9:16 的 10 秒饮品短片，冰块落入杯中，镜头快速推进，带清凉环境声，不添加功效。

**交付要求**：先确认画幅、时长、分辨率和费用，生成后检查竖屏裁切、声音和产品事实。

下面是逐步调用结构，不是一次自动执行的脚本。所有 `<...>` 必须替换成本次工具真实返回的值，不能把占位字符串提交给服务端。

```json
[
  {
    "name": "get_user_info",
    "arguments": {}
  },
  {
    "name": "list_models",
    "arguments": {
      "schemaVersion": 2,
      "modelType": "VIDEO",
      "query": "Gemini Omni Flash 1.2",
      "limit": 20
    }
  },
  {
    "name": "get_model",
    "arguments": {
      "schemaVersion": 2,
      "publicModelId": "<从 list_models 原样取得的 publicModelId>",
      "sections": ["parameters", "pricing", "examples"]
    }
  },
  {
    "name": "create_media_upload",
    "arguments": {
      "filename": "<用户授权素材的文件名；纯文生图/文生视频时省略>",
      "contentType": "<本次素材 MIME 类型；纯文生图/文生视频时省略>",
      "sizeBytes": "<本次素材实际字节数；纯文生图/文生视频时省略>"
    }
  },
  {
    "name": "complete_media_upload",
    "arguments": {
      "mediaId": "<create_media_upload 返回的 mediaId；宿主按返回 method/headers PUT 原始字节后确认>"
    }
  },
  {
    "name": "generate_video",
    "arguments": {
      "publicModelId": "<从 list_models 原样取得的 publicModelId>",
      "routingMode": "<从 model.routingModes 选择>",
      "prompt": "做一条 9:16 的 10 秒饮品短片，冰块落入杯中，镜头快速推进，带清凉环境声，不添加功效。",
      "imageMediaIds": ["<完整媒体上传后得到的图片 mediaId；无则省略>"],
      "videoMediaIds": ["<完整媒体上传后得到的视频 mediaId；无则省略>"],
      "audioMediaIds": ["<完整媒体上传后得到的音频 mediaId；无则省略>"],
      "params": "<按 paramsSchema 填写的模型参数，不能使用占位字符串>",
      "dryRun": true
    }
  },
  {
    "name": "generate_video",
    "arguments": {
      "publicModelId": "<同一次已确认的具体型号>",
      "routingMode": "<同一次已确认线路>",
      "prompt": "做一条 9:16 的 10 秒饮品短片，冰块落入杯中，镜头快速推进，带清凉环境声，不添加功效。",
      "imageMediaIds": ["<本次实际使用的图片 mediaId；无则省略>"],
      "videoMediaIds": ["<本次实际使用的视频 mediaId；无则省略>"],
      "audioMediaIds": ["<本次实际使用的音频 mediaId；无则省略>"],
      "params": "<本次实际参数>",
      "pricingSnapshot": "<最后预检返回且匹配型号/线路/档位的快照>",
      "clientRequestId": "<本次付费意图的稳定 UUID>"
    }
  },
  {
    "name": "get_generation_task",
    "arguments": {
      "taskId": "<正式提交返回的 taskId>"
    }
  }
]
```

### 示例 2：参考图镜头试验

**用户表达**：用这张产品图做 5 秒环绕镜头，保留包装正面，背景为浅灰棚拍。

**执行方式**：复用已经取得的模型契约和素材 ID；如果业务输入发生变化，重新 `get_model`、上传缺失素材并预检。为独立风格、独立视频或独立 prompt 分别使用自己的 `clientRequestId`，不能用一个批量任务冒充多个独立请求。

**输出重点**：确认参考图授权和模式，交付时说明是图生视频还是参考生视频，不混用概念。

## 相关文件

- [运行与恢复规则](references/runtime.md)
- [提示词与场景库](references/prompt-library.md)
- [视频提示词质量指南](references/video-prompt-quality.md)
- [版本记录](CHANGELOG.md)
