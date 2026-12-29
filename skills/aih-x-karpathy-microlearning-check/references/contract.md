# 交付契约

## lesson-card.md

先验预测、计算图节点、手算结果、局部导数与链式累加。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## learning-evidence.json

pre_answer、feedback、transfer_answer、tested、unresolved。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## exercise-check.md

如有实测则记录命令/步长/误差；否则写not_run。

以 UTF-8 保存；JSON 必须可解析。未知值用 null 并附原因，不用示例值占位。

## 通用证据字段

每项实质判断关联 source_id、source_url 或用户材料位置，记录 source_kind（primary/secondary/user/synthetic）、published_at（未知则null）、checked_at、locator、许可范围及 claim_status（self_report/verified_for_scope/inference/unknown）。截图或原帖链接存在，不等于内容已读。

只使用必要摘要；避免保存完整受保护原文或将付费材料重新分发。合成样例与真实产物应分目录，不为方便验收篡改真实输入。

## 完成门槛

- 文件确实存在、能打开，并包含本次任务的具体结果，不仅是方法介绍。
- 进入迁移题，不直接称精通。
- 定位漏乘内层导数2。
- 不以该差分作唯一判断。
- 标练习设计完成而非学习验收完成。

来源无法核验或外部执行未获授权不阻止交付本地待核稿，但状态必须准确。终局写 local_draft / verified_for_scope / held 中合适的一项；没有 published 状态可凭空填写。
