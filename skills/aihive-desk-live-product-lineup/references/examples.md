# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：给今晚两小时直播整理这十二个商品的排品表。

实际执行：按用户指定顺序和重点分配时段，关联商品编号与资料，列出库存过期的三个SKU。

验收：总时长合理且商品齐全，库存不明有提示，没有开播操作。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：前半场只卖现货，预售放最后，帮我改排品。

实际执行：依据已确认现货与预售标签重排，并保留预售发货时间的批准来源。

验收：预售未混入现货时段，来源不明标签未强制分类。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、live_session_id、product_sequence、product_id。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
