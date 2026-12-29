# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：查前台这周还有哪些快递没被领走。

实际执行：以收件登记对照内部领件记录，物流签收只作参考。

验收：未领取清单带运单尾号和登记位置，不暴露完整地址。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：快递月结账里是不是有重复收费？

实际执行：按运单和收费项检查重复，列候选及原账单行。

验收：只标待核实，不自动向快递公司提出索赔。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、waybill_code、logistics_state、internal_pickup_state、billing_amount、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
