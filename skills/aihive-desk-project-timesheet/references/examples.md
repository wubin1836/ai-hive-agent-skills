# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：汇总本月每个项目用了多少工时，列漏填的。

实际执行：只按指定有效状态汇总，以应填报日历检查缺报。

验收：汇总可展开，缺报人员不被写成缺勤。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：有人一天报了30小时，帮我看看是重复还是跨项目。

实际执行：检查记录号、日期和区间，列重复候选与真实多项填报。

验收：保留原值和来源，不自动压成8小时。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、employee_id、project_id、work_date、reported_hours、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
