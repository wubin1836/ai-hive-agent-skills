# 运行与恢复规则

本文件适用于 Gemini Omni Flash 1.2 视频生成与编辑。执行前再次确认模型与价格来自当前 AI-HIVE Connector，不使用静态文案替代实时契约。

## 1. Connector 就绪

1. 确认 WorkBuddy 会话中存在 AI-HIVE Connector。
2. 检查 `list_models`、`get_model`、`create_media_upload`、`complete_media_upload`、`generate_video` 和 `get_generation_task` 是否可用。
3. 工具缺失或未连接时，引导用户完成连接；不要要求用户提供 API Key、Token 或带认证信息的 URL。
4. 连接状态无法核验时，交付方案和缺口，不伪造安装、授权或生成状态。

## 2. 模型匹配

1. 使用 `list_models(schemaVersion=2, modelType="VIDEO", query="Gemini Omni Flash 1.2")`。
2. 只允许精确名称：

- Gemini Omni Flash 1.2 文生视频
- Gemini Omni Flash 1.2 图生视频
- Gemini Omni Flash 1.2 参考生视频
- Gemini Omni Flash 1.2 视频编辑

3. 原样使用返回的完整 `publicModelId`，不从显示名拼接。
4. 目录没有精确型号时停止，不换用近似模型。
5. 多个具体型号需要按用户意图推荐，但推荐也必须经过费用展示与确认。

## 3. 详情与线路

1. 第一次 `get_model` 先省略 `routingMode`。
2. 从 `model.routingModes` 选择一条真实支持线路。
3. 如模型提供档位，使用当前返回的档位和匹配的 `pricingSnapshot`。
4. 不默认填 `COST_FIRST`，不传模型未声明的参数。
5. 详情返回的能力、素材限制、参数、价格和例子共同构成本次契约。

## 4. 素材上传

1. 只上传用户明确选择且有权使用的素材。
2. 调用 `create_media_upload`，由宿主按返回的 method/headers PUT 原始字节，再调用 `complete_media_upload`，保留真实 `mediaId`。
3. 图片单文件当前上限为 30MiB；模型可能更严格，必须同时满足。
4. 视频、音频和参考素材的格式、大小、数量与时长以本次模型为准。
5. 上传失败时停止生成，不编造 mediaId，不把本地路径发给生成工具。

## 5. 预检与费用

1. 以本次真实参数调用 `generate_video(dryRun=true)`。
2. 检查参数是否有效、素材是否完整、是否能生成、费用是否完整。
3. 任一项不完整时先说明缺口，不直接正式提交。
4. 多风格、多视频、多独立 prompt 分别预检，分别记录报价。
5. `dryRun` 成功不代表生成成功或最终费用一定不变。

## 6. 付费提交

1. 展示具体型号、线路、档位、输出规格、数量、prompt 摘要和费用。
2. 用户确认后正式调用 `generate_video`。
3. 携带最后预检返回且匹配型号/线路/档位的 `pricingSnapshot`。
4. 携带同一付费意图的稳定 UUID `clientRequestId`。
5. 图片的 `batchSize` 只能表示同一 prompt 的多候选；不同风格用不同请求。视频不伪造批量字段，多条视频分别预检和提交。

## 7. 查询与恢复

1. 正式提交返回 `taskId` 后只查询原任务。
2. 本地等待超时不等于失败，不新建第二个付费任务。
3. `REQUEST_OUTCOME_UNKNOWN` 停止自动重试，保留原编号并核查。
4. `REQUEST_IN_PROGRESS` 继续查询原任务。
5. `PROVIDER_TIMEOUT` 只有确认原请求未执行且服务端允许恢复时才重试。
6. `MODEL_UNAVAILABLE`、`PRICE_CHANGED` 或业务参数改变时，重新展示选择、契约和费用。
7. 部分失败只处理失败项，不重跑成功项。

## 8. 结果核验

1. 检查真实任务状态，不以任务创建或查询成功代替完成。
2. 图片逐字核对文字；视频核对主体、动作、镜头、声音和画幅安全区。
3. 对人物、声音、商标、角色 IP、第三方素材和商品事实逐项检查权利与准确性。
4. 输出真实结果、模型、线路、任务、费用和未完成项。
