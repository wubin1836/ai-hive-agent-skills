# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：检查满二百减三十的配置有没有漏项，先不要上线。

实际执行：对照批准规则检查SKU和活动时间，在本地测试199.99、200和200.01的边界。

验收：边界结果可复算，未启用活动或发券。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：客户说券用不了，帮我从这份规则和订单资料查原因。

实际执行：比较订单时间、商品范围及门槛口径，区分已证实不满足项和需平台查询项。

验收：结论对应来源，不凭经验承诺补券或退款。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、promotion_id、rule_field、check_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
