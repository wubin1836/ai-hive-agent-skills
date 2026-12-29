# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：列未来一周该到但还没到齐的采购订单。

实际执行：按订单行计算剩余量并匹配确认交期，分批收货逐笔扣减。

验收：只列剩余量，已到齐行不混入待交名单。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：供应商说推迟三天，先别改原交期。

实际执行：把请求延期与已确认日期分栏保留。

验收：原承诺仍是逾期基准，变更待确认清楚可见。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、order_line_id、confirmed_due_date、open_qty、tracking_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
