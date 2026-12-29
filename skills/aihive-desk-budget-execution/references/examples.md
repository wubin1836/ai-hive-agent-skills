# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：算各部门本季度预算执行，未付款采购也要看占用。

实际执行：把实际与未转实际的采购占用分栏计算。

验收：同笔采购不双扣，预算余额和可用余额分别显示。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：找出超预算的费用明细，不要只给比例。

实际执行：按确认科目映射支出并展开超出项目的单据。

验收：金额可回查，预算为零的项目不显示无意义比率。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、budget_item_id、currency、actual_amount、open_commitment、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
