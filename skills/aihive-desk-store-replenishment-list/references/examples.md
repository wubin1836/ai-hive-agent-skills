# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：根据今天盘的货架库存做一张补货单，目标库存按表里来。

实际执行：按目标值和整包数量算建议，区分后仓能补的和需要申请的商品。

验收：每个建议可复算，没有下采购单。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：昨天已经申请了一批，今天别重复补。

实际执行：按SKU关联未完成申请及在途记录，从建议需求中按规则扣除已确认供给。

验收：重复申请被标记，状态不明的在途未当作已经到货。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、store_id、sku、suggested_quantity。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
