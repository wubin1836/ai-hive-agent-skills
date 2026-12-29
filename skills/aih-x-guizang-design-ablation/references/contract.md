# 交付契约

## ablation-plan.json

fixed_controls、one_changed_variable、variants、evaluation_task、budget、execution_status。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## review-cards.md

阅读与边界案例、通过标准、待人工核验项。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## original-design-brief.md

用户品牌原创方案；不含借用人物背书。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## 通用证据字段

每项实质判断关联 source_id、source_url 或用户材料位置，记录 source_kind（primary/secondary/user/synthetic）、published_at（未知则null）、checked_at、locator、许可范围及 claim_status（self_report/verified_for_scope/inference/unknown）。截图或原帖链接存在，不等于内容已读。

只使用必要摘要；避免保存完整受保护原文或将付费材料重新分发。合成样例与真实产物应分目录，不为方便验收篡改真实输入。

## 完成门槛

- 文件确实存在、能打开，并包含本次任务的具体结果，不仅是方法介绍。
- 按预设任务报告差异与限制。
- 判混杂，不能归因字号。
- 明确规格稿，不宣称成片。
- 保留功能分析，另做原创构成。

来源无法核验或外部执行未获授权不阻止交付本地待核稿，但状态必须准确。终局写 local_draft / verified_for_scope / held 中合适的一项；没有 published 状态可凭空填写。
