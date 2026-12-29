# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：招标文件300页，列要交的附件，再检查投标书漏了什么。

实际执行：提取带条件和页码的目录，逐项定位投标文件的实际响应。

验收：目录与缺项表有双向来源，不给保证通过结论。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：补遗改了附件名称，核对我们还用没用旧版。

实际执行：比较有效补遗与投标附件编号名称和内容位置，合并多处引用。

验收：新增替换关系可见，歧义条款待负责人确认。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、requirement_id、applicability、response_ref、review_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
