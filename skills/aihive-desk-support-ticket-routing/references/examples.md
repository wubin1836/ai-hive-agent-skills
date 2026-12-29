# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：按这张规则把未分配售后工单分给对应产品组，先给预览。

实际执行：依据产品型号匹配队列，列出缺型号及规则重叠工单，保留现有负责人。

验收：每个拟分配都有规则依据，没有实际派单。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：把我确认过的十个工单分过去，别动其他工单。

实际执行：核对十个工单最新状态，执行明确授权的分配并记录回执；发生并发改派的条目停止。

验收：仅确认范围有真实成功记录，其他工单不受影响。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、ticket_id、target_queue、routing_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
