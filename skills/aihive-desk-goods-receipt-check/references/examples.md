# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：订单100件，送货单100件，仓库只签了96件，做差异表。

实际执行：三种数量分栏对照并定位4件差额来源。

验收：不按送货单认定已收100件，差额标待复查。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：同款两种规格分三批到货，核对有没有收错。

实际执行：按订单行及规格累计批次记录，错配候选单列。

验收：每批可回查，不把不同规格数量混加。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、order_line_id、ordered_qty、delivered_qty、counted_qty、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
