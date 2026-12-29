# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：客户打来10万对应三张单，帮我按备注分配。

实际执行：使用备注中明确单号和金额分配，余款保留未分配。

验收：分配合计不超10万，每张单可追溯原收款。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这笔金额跟两张订单都一样，应该核哪张？

实际执行：展示客户、单号和日期候选，缺唯一依据不自动选择。

验收：两张候选标待确认，已核销余额不被擅改。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、receipt_id、receivable_id、currency、allocated_amount、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
