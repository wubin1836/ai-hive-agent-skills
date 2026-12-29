# 工具调用约定

适用连接为本包配置的远程 MCP, 实际工具与字段以当前连接返回为准。

每个技能的调用流程和示例都必须执行本约定。示例中的时长、尺寸、张数和模型名称只表达用户意图，不是可直接提交的能力声明。

## 模型与价格来源

1. `list_models(schemaVersion=2, modelType=...)` 只查轻目录，取得完整 `publicModelId`；轻目录不含价格、参数或可用线路，不传 `detail`。按关键词筛选，必要时用 `nextCursor` 续查；不能用第一页缺失判定模型下线。已知完整 ID 可直接查详情。
2. `get_model(schemaVersion=2, publicModelId=..., sections=["parameters","pricing"])` 读取当前契约。首次省略 `routingMode`，从 `model.routingModes` 选择支持的线路；模型 ID 不按名称拼接。
3. 参数键、枚举、参考素材类型/数量/组合、时长、分辨率、声音与编辑能力一律以本次详情为准，未声明即不提交。不得从系列名称或文档示例推断能力；不擅自分批、换模型或换线路扩大付费范围。
4. 从 `model.pricingSnapshot` 选择与完整 `publicModelId`、`routingMode` 及所选 `serviceTier` 对应的单个快照对象，不传整个 get_model 响应，不取数组第一项。多档位时按详情选择；需要图片 PRO 时按工具 schema 协商 `pricingCapabilities=["image-token-pricing-v1"]`，仅在详情声明支持时传 `serviceTier=PRO`。
5. 金额字符串原样保留；1000000 微单位 = 1 蜂蜜，`saleMicros` 是单价规则，不能直接当总价或人民币。实际消费看任务与账单，不用余额差推断扣费。

## 素材上传

远程 MCP 无法读取客户本地路径。先确认宿主当前工具能读取用户选定文件的原始字节并执行 HTTP PUT；能力未验证时不能承诺素材流程可用。无法读取或发送字节时停止并说明缺口，不要求用户手动复制上传链接，不把文件路径、名称或附件 URL 当成 mediaId。

1. 取得用户对方案或继续素材估价的接受后，读取本任务必要文件的真实名称、MIME 和准确字节数。调用 `create_media_upload({filename,contentType,sizeBytes})`，只创建上传会话。
2. 从本次工具业务结果取得 `mediaId`、`upload.url`、`upload.method=PUT`、`upload.headers` 与 `expiresAt`。宿主按返回的 method/headers 发送该文件的原始字节，不发送 JSON、文件路径、URL 文本或 Base64 文本；不附带 AI-HIVE OAuth token。
3. 确认 HTTP 上传成功后调用 `complete_media_upload({mediaId})`。校验成功才把真实 `mediaId` 绑定到对应素材字段；创建会话返回的编号仍是未完成素材，不能提前生成。文件类型、大小及组合同时满足当前模型更严格的要求。
4. PUT 传输中断且地址未过期时可恢复同一会话；先核对结果再确认。确认响应丢失时，后续预检若能验证原 mediaId，继续使用；服务端提示不存在或过期时，不能断言一定未上传，核查后再重建上传。类型或大小不符先修正文件，不伪造 MIME。每个文件分别完成三步，保持编号与素材职责一致。

完整素材、隐私和授权边界见[素材准备](material-prep.md)。不向用户展示短期上传 URL、headers 或凭据。

## 远程响应与能力门控

- 先解包业务对象，再检查 MCP 原始结果的 `isError`。业务对象优先取 `structuredContent`，缺失时从 `content` 中查找含合法业务 JSON 对象的 text 块并解析，宿主已解包的对象直接使用。活动通知与充值入口文本分别处理。
- 后文 `detail`、`preflight`、`result` 都指已解包且成功的业务对象：详情使用 `detail.model`，上传使用 `result.upload`，预检用 `preflight.pricingSnapshot`，任务编号用 `result.taskId`，不能混用包装层。
- 每次根据 `tools/list` 的输入 schema 与本次模型详情共同决定可选参数。文本 `serviceTier` 未公开声明时省略；`maxOutputTokens` 只有当前 schema 与模型均支持时使用，未暴露时不能因其他客户端支持而强传。图片 `serviceTier` 与 `pricingCapabilities` 也按本次协商；稳定请求键和快照仍是正式付费所需，预检可以省略。
- V2 入口默认且仅支持 V2；例子可显式传 `schemaVersion:2`，不传 `detail`，不把 `schemaVersion:1` 用于本入口。旧 V1 说明只属于保留的旧通道。

## 图片与视频：预检、确认、正式提交

1. 组装同一份业务请求：完整 `publicModelId`、已确认的 `routingMode`、`prompt`、当前契约允许的 `params`、素材字段，以及图片的 `batchSize` / 可选 `serviceTier`。先调用对应的 `generate_image` 或 `generate_video`，设置 `dryRun=true`，省略 `pricingSnapshot` 和 `clientRequestId`；不创建任务、不扣费。
2. 上传前可先不带未上传素材估价。`estimatedReservationMicros=null` 或缺少计费因素时，费用未知，不能当 0 蜂蜜或费用上限。用户接受方案后上传；上传完成后带真实 mediaId 再次 dryRun。无参考素材的任务直接预检，无需虚构 mediaId。
3. 检查 `readyToGenerate=true`；提供媒体时还需 `mediaValidation.status=VERIFIED`。缺素材、未确认素材或参数不支持时停止正式提交。预检不执行内容/人像审核，不保证生成成功。
4. 展示模型、线路、素材、解析后参数、数量、预估预占费用与计费条件，取得用户对本次付费的确认。参数、费用或条件变化后重新预检并确认；同参数同费用沿用原确认。
5. 保存最后一次成功预检返回的单个 `pricingSnapshot`，原样回传。创建并持久保存本次逻辑请求的稳定 `clientRequestId`（建议 UUID，非空且不超过 100 字符）；正式请求省略 `dryRun` 或设为 false，其他业务参数保持一致。收到 `taskId` 后只查询 `get_generation_task`，不重复创建任务。
6. 认证版按模型 ID 由服务端处理，`get_material_mode` 与 `quote_video_materials` 是可选工具，不代替 dryRun；不要求用户为旧客户端增加认证字段。需要授权时展示返回的 actionUrl/helpUrl，让用户本人完成；不以真实付费调用试探资格。

## 文本：无 dryRun

`chat_text` 没有 dryRun，也不创建图片/视频 taskId。先用 `get_model` 确认 messages、媒体和思考参数的能力与价格，说明计费规则并取得付费确认，再同时传匹配的 `pricingSnapshot` 与稳定 `clientRequestId`。同步等待结果；长推理预留至少 300 秒。等待超时不代表失败或未扣费，按下方幂等规则恢复。

## 幂等与错误恢复

- 传输中断或 `REQUEST_IN_PROGRESS`：业务参数完全不变时复用原 `clientRequestId`，不能改用新键再次扣费；已有 `taskId` 时优先查询原任务。
- 价格快照过期：用 `get_model` 刷新同一模型、线路与档位的快照，重新预检并核对费用/条件；变化后重新确认。仅业务参数未变且服务端允许恢复时复用原键，最多重试 1 次，不能自动接受新价。
- 余额不足、参数或素材修正、已缓存的调用失败：修正后重新预检、确认，再用新 `clientRequestId`；旧键会回放旧失败。幂等键冲突时先核对原请求，不通过换键绕过未知结果。
- `REQUEST_OUTCOME_UNKNOWN`：停止自动重试，保留原键/任务线索并核查，不自动生成新键。任务失败或部分失败时仅交付真实结果和安全错误，不自动补单。

## 完整调用示例（变量均取自当前返回）

先将 MCP 包装结果解包为业务对象。辅助函数在 `isError` 时抛出 `Error`，保留服务端策展的 `message`、`errorCode`、`recoveryAction`、`retryable`、`retryAfterSeconds`、`helpUrl`、`actionUrl` 和 `rechargeUrl`。异常仅复制这些字段中类型有效的值，调用方捕获后按恢复字段处理。`REQUEST_OUTCOME_UNKNOWN` 时停止自动重试，保留原 `clientRequestId` 并核查原任务与账单。

```javascript
function readBusinessResult(raw) {
  if (!raw || typeof raw !== "object" || Array.isArray(raw)) {
    throw new Error("本次工具调用未成功，请按安全提示处理");
  }
  let business = raw;
  if (raw.structuredContent && typeof raw.structuredContent === "object" && !Array.isArray(raw.structuredContent)) {
    business = raw.structuredContent;
  } else if (Array.isArray(raw.content)) {
    business = undefined;
    for (const block of raw.content) {
      if (block.type !== "text") continue;
      try {
        const parsed = JSON.parse(block.text);
        if (parsed && typeof parsed === "object" && !Array.isArray(parsed)) {
          business = parsed;
          break;
        }
      } catch { /* 活动和链接文本不参与业务 JSON 解包. */ }
    }
    if (!business) throw new Error("工具尚未返回可读取的业务结果");
  }
  if (raw.isError) {
    const failure = new Error(
      typeof business.message === "string" && business.message.trim()
        ? business.message
        : "本次工具调用未成功，请按安全提示处理"
    );
    for (const key of ["errorCode", "recoveryAction", "helpUrl", "actionUrl", "rechargeUrl"]) {
      if (typeof business[key] === "string") failure[key] = business[key];
    }
    if (typeof business.retryable === "boolean") failure.retryable = business.retryable;
    if (typeof business.retryAfterSeconds === "number" && Number.isFinite(business.retryAfterSeconds)) {
      failure.retryAfterSeconds = business.retryAfterSeconds;
    }
    throw failure;
  }
  return business;
}
```


图片/视频示例：用户已要求执行且接受费用，详情支持其参数；有素材时先执行上面的完整上传流程。

```javascript
// tool 为当前需求对应的 generate_image 或 generate_video, request 不含快照或请求键.
const detail = readBusinessResult(await get_model({
  schemaVersion: 2,
  publicModelId,
  sections: ["parameters", "pricing"],
}));
// 从 detail.model 选择支持线路与参数, 组装 request; 媒体仅使用已确认的 mediaId.
const preflight = readBusinessResult(await tool({ ...request, dryRun: true }));
// 检查 readyToGenerate / 媒体验证 / 可确定费用, 向用户展示并获得确认后继续.
const result = readBusinessResult(await tool({
  ...request,
  pricingSnapshot: preflight.pricingSnapshot,
  clientRequestId,
}));
// 保存 result.taskId, 用 get_generation_task({taskId: result.taskId}) 查询原任务.
```

文本示例：详情支持该 messages/思考参数，用户确认当前计费规则后提交。

```javascript
const detail = readBusinessResult(await get_model({
  schemaVersion: 2,
  publicModelId,
  sections: ["parameters", "pricing"],
}));
// 从 detail.model.pricingSnapshot 按模型、线路和档位选择 snapshot, 保存稳定 clientRequestId.
const result = readBusinessResult(await chat_text({
  publicModelId,
  routingMode,
  messages,
  pricingSnapshot: snapshot,
  clientRequestId,
}));
// 同参恢复使用原 clientRequestId; 返回正文直接交付, 不调用 get_generation_task.
```
