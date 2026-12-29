# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：帮这6位候选人安排两轮面试，别撞面试官会议。

实际执行：按提供空档及轮次顺序求交集，列未能安排场次。

验收：每场时间明确且无已知冲突，未自动发邀请。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：上海和伦敦面试官一起面试，查时区有没有排错。

实际执行：按明确日期换算双方时区并对照空闲时段。

验收：排期同时显示时区，无法验证的可用性不假定空闲。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、candidate_code、interview_start、interviewer_code、schedule_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
