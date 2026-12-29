# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把已批准付款按我设的周二周五批次整理。

实际执行：使用明确规则归档日期，排除已付款并列缺材料项。

验收：批次金额可复算，未批准未混入可执行付款名单。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：看看这张付款单是不是安排了两次。

实际执行：按稳定申请号核对各版本和批次，保留有效状态来源。

验收：重复候选有位置，不自动取消付款或修改银行指令。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、payment_request_id、batch_date、currency、scheduled_amount、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
