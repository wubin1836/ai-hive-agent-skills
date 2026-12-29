# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：看看谁借的投影仪还没还。

实际执行：按设备编号和借用单匹配归还，列截至今日仍在借的记录。

验收：每项有领用日期和证据，未约定日期不标逾期。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：领了20张工卡只还了15张，剩余也记上。

实际执行：以数量型借用记录做部分归还核销。

验收：在借余额为5张，原领用与归还记录均保留。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、loan_id、item_id、outstanding_qty、due_date、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
