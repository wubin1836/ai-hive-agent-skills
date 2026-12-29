# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把今天这批微信聊天里的订单整理成接单表。

实际执行：按会话提取明确订单，合并同一客户后续改色消息，待付款和地址缺失分别标注。

验收：每行有来源消息与状态，问价客户没有被登记为成交。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这些截图可能有重复，帮我和昨天订单核对。

实际执行：优先用订单号，再结合会话与商品明细查重，将不确定同名订单送人工确认。

验收：确定重复不再生成新增行，疑似重复未擅自删除。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、order_id、sku、order_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
