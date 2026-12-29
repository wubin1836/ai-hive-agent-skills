# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：检查这批收货地址哪些不能直接发货。

实际执行：标注缺门牌、手机号被截断及省市冲突，按订单生成待补字段表。

验收：每条问题可定位订单，未擅自补写收件人信息。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：聊天里客户补了地址，帮我生成更新草稿。

实际执行：关联客户最新明确确认消息与订单，保留旧地址对照，只纳入可唯一匹配项。

验收：新地址均有消息来源，未确认匹配没有覆盖原值。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、order_id、address_issue、review_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
