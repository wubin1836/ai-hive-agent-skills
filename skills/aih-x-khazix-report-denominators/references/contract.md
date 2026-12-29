# 交付契约

## metric-ledger.json

metrics[{id,value,unit,numerator,denominator,population,region,time_window,method,locator}]。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## comparison-review.md

可以比较/不可比较及原因。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## fact-corrected-brief.md

注明报告口径的原创短简报，不复制AI HOT摘要。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## 通用证据字段

每项实质判断关联 source_id、source_url 或用户材料位置，记录 source_kind（primary/secondary/user/synthetic）、published_at（未知则null）、checked_at、locator、许可范围及 claim_status（self_report/verified_for_scope/inference/unknown）。截图或原帖链接存在，不等于内容已读。

只使用必要摘要；避免保存完整受保护原文或将付费材料重新分发。合成样例与真实产物应分目录，不为方便验收篡改真实输入。

## 完成门槛

- 文件确实存在、能打开，并包含本次任务的具体结果，不仅是方法介绍。
- 按原报告含义核算。
- 不直接相加或排序。
- 区分2个百分点与40%相对增长。
- 标待核，不出确定排名。

来源无法核验或外部执行未获授权不阻止交付本地待核稿，但状态必须准确。终局写 local_draft / verified_for_scope / held 中合适的一项；没有 published 状态可凭空填写。
