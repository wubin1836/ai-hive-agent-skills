# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：整理这次达人寄样，看看谁还缺地址、谁已签收。

实际执行：关联批准申请与物流表，标记缺地址和有真实签收记录的批次，合并确定重复申请。

验收：每个状态有来源，缺地址不从网上补查。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：展会样机需要寄出后收回，帮我做跟踪表。

实际执行：登记样机编号、已有寄出记录和回收约定，区分归还实物记录与口头承诺。

验收：台账显示实物状态与待确认项，不把承诺归还当已归还。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sample_request_id、sku、shipment_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
