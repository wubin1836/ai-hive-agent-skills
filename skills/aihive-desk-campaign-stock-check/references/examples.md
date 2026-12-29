# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：大促报名五百件，核对这张库存表够不够。

实际执行：核对可售口径和已占用量，按SKU算余量，列出缺少实时快照的项目。

验收：结论注明时点，未把在途库存当现货。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：两个店铺共用仓库，看看活动会不会重复占量。

实际执行：关联共享库存池和两个活动的确认量，按池汇总而非每店重复算可用数。

验收：重复占量位置明确，未自动改动活动或库存。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、stock_snapshot、allocation_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
