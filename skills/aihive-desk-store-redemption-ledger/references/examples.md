# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：核对昨天到店表和团购核销导出，找漏记的。

实际执行：按核销流水关联到店服务，区分已有核销未登记和到店但未确认核销两类。

验收：每项有来源状态，没有补做平台核销。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：两份核销导出时间重叠，帮我去掉重复计次。

实际执行：以真实流水ID确认重叠，保留所有来源记录，生成不重复的核对台账。

验收：唯一流水只计一次，撤销和异常状态未丢失。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、redemption_id、order_id、verification_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
