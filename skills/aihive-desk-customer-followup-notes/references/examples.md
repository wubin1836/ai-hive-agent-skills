# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把这十条已完成的回访记录整理成表。

实际执行：按客户和回访ID提取接通状态与明确意见，对无录音或文字佐证项标记待核实。

验收：未接通不算完成有效访谈，每项结论有来源。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：客户说不再接营销电话，这条也记上。

实际执行：保留明确拒绝联系的原话及时间，生成对应字段更新草稿，不扩大为其他渠道许可。

验收：拒绝信息清楚保留，没有新增触达行为。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、followup_id、customer_id、contact_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
