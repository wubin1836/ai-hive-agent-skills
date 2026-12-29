# 错误、状态与恢复

内容版本 1.3.0；按当前工具真实返回判断，不以旧文案、HTTP 状态或原始供应商错误猜原因。

## 安全错误与任务状态

向用户只说明当前状态、安全原因与可执行下一步。可使用工具策展后的 `message`，或任务的 `failure.summary`、`failure.suggestion`；用户明确排查时可附安全错误码。不要输出内部异常、堆栈、完整上游响应、SQL、供应商信息、密钥、上传 URL 或 headers，也不要把恢复字段逐字当作用户待办。

| 状态 | 下一步 |
|---|---|
| `PENDING` / `SUBMITTED` / `PROCESSING` | 查询同一真实 taskId；没有数字进度时不估算 |
| `COMPLETED` | 检查实际结果列表，返回所有可用结果与明确的部分失败信息；不保证一定有 URL |
| `FAILED` | 展示安全失败摘要与建议，核对账单，不承诺退款或自动重做 |
| 本端超时/网络中断 | 仅结果未确认；已拿到 taskId 只查原任务，无 taskId 按原键同参恢复 |
| 文本同步超时 | 恢复原 chat_text 请求；没有文本 taskId 就不轮询生成任务 |

## 分情况处理

| 可观察情况 | 执行动作与原因 |
|---|---|
| 钱包为 0，但尚无调用拒绝 | 不提前阻断；按账户实际权益、rechargeGuide 与当前模型支持处理，不猜订阅余额 |
| 实际调用明确积分不足 | 停止新的付费提交，展示返回的 rechargeUrl 可点击链接；充值后等用户确认继续 |
| 首屏没有指定模型 | 使用 query 定位或沿 nextCursor 续页；已知完整 ID 可读 get_model，不凭首屏宣告下线 |
| 查询耗尽仍未找到/详情不可用 | 说明本次可观察结果；请求是否改方案，不静默换模型或收费档位 |
| 参数不支持 | 读当前 get_model，修正键、类型和允许值；条件或费用变化重新确认 |
| 文件不可读、过大或格式不支持 | 仅处理用户授权的文件；按素材指南检查，不伪造 MIME 或自动扫描其他目录 |
| 上传成功但模型拒绝媒体 | 上传规则与模型媒体契约不同；检查 mediaRequirements 与组合限制，不能把成功上传当兼容证明 |
| 音频组合不支持 | 说明当前能力；用户同意后移除音频或换兼容方案，不用声音描述冒充原文件 |
| 快照过期/价格已更新 | 读 get_model 或重新 dry-run，展示变化并重新确认；同业务参数恢复保留原键 |
| clientRequestId 冲突 | 保留原任务；不同业务参数使用新的请求键，不能覆盖原结果 |
| REQUEST_IN_PROGRESS | 按当前恢复建议用原键同参恢复，不另开收费请求 |
| REQUEST_OUTCOME_UNKNOWN/恢复后仍不明 | 停止自动恢复，查询可用历史任务和账单并人工核查，不声称没有扣费 |
| 上游审核拒绝 | 只转达安全摘要；不推断素材一定是真人、标准版一律拒绝或认证版必过 |
| 资格或授权待完成 | 展示 helpUrl/actionUrl，用户本人完成；不能用付费提交探测资格 |
| 普通连接失败或 OAuth 过期 | WorkBuddy 中重新连接当前 AI-HIVE 连接器；不索要 Token、不建议撤销全部 Token |
| 重连仍失败 | 保留脱敏发生时间、版本、系统与安全错误摘要供排查；不反复付费调用测连接 |
| 403/权限类错误 | 区分连接、账户权限与业务资格，以安全消息为准，不能一律重做 OAuth |

## 幂等与付费恢复

正式生成使用稳定 `clientRequestId`。传输中断、处理中或刷新过期报价时，用原键和相同业务参数恢复；报价变化须先取得用户确认。修改参数、素材、积分或已经缓存的失败后，用户确认继续再用新键。已有 taskId 只查原任务，部分失败仅处理失败项。

充值完成不是自动付费重试授权。保留原模型、范围与费用条件，由用户确认是否继续，再按真实恢复建议决定沿原键恢复还是新键提交。不为“试一下”换模、换收费档位或重复创建任务。

## 费用核查

价格快照约束报价，不是实际消费。任务优先转达 `billing.display`；需要核查时用当前可用的账单工具，区分结算、预占与释放。预占和释放不计消费，钱包差不代表某批任务消费，金额缺失或 `billing:null` 也不代表免费。任务覆盖不全或 `settlementComplete:false` 时，合计不是最终费用。

查询特定批次时使用真实 taskIds，并覆盖所有结算日期；账单分页继续读取返回的游标。模型消费使用蜂蜜，充值实付金额使用元，不把 micros 整数文本直接当蜂蜜或人民币。

## 可执行的官方入口

优先显示本次工具返回的 `rechargeUrl`、`helpUrl`、`actionUrl`，不猜充值菜单或账户路径。没有链接时仅使用已确认的官方入口：

- [登录/注册](https://ai-hive.cn/login?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-gateway-openai-compatible-endpoint-migration&utm_content=ai-hive-gateway-openai-compatible-endpoint-migration)
- [模型目录](https://ai-hive.cn/platform/models?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-gateway-openai-compatible-endpoint-migration&utm_content=ai-hive-gateway-openai-compatible-endpoint-migration)
- [帮助文档](https://ai-hive.cn/platform/docs?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-gateway-openai-compatible-endpoint-migration&utm_content=ai-hive-gateway-openai-compatible-endpoint-migration)
- [认证资格指南](https://ai-hive.cn/certified-materials?utm_source=skillhub&utm_medium=skill&utm_campaign=ai-hive-gateway-openai-compatible-endpoint-migration&utm_content=ai-hive-gateway-openai-compatible-endpoint-migration#guide)

凭据泄露的处置由用户通过官方账户安全功能自主决定，不是普通连接失败的默认恢复步骤。

## 输出模板

**成功**：可用结果 + 实际消费或待结算状态 + 必要限制。活动/公告按[用户通知](tool-catalog.md#用户通知)处理，严格 JSON 或用户拒绝促销时不追加。

**失败**：当前状态 + 安全摘要 + 下一步 + 本次返回的官方链接。不向用户倾倒内部字段或诊断。

**部分失败**：逐任务/逐结果列出已完成项、失败项、待确认项和费用状态；保留成功内容，不自动把全部请求重做一遍。
