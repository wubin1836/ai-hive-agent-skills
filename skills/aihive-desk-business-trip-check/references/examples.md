# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：对一下下周出差的机票、酒店和审批有没有日期不一致。

实际执行：连接有效订单与批准行程，列日期、城市及人员差异。

验收：每条冲突带订单来源，取消订单未计入行程。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：帮我把这次出差要备案的附件列齐。

实际执行：按公司清单关联订单与批准文件，标缺件和替代件待确认。

验收：交付附件索引，不宣称费用已可报销。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、trip_id、traveler_code、segment_start、check_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
