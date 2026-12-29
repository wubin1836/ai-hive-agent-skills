# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把本月漏卡和迟到列出来，已补卡的剔开。

实际执行：按工号班次匹配打卡与补卡审批，保留待审批记录。

验收：已获批补卡不再计入待处理，每条异常有日期与依据。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：夜班23点到早8点，总被算漏卡，帮我核对。

实际执行：按用户定义的夜班归属日跨日配对上下班卡。

验收：夜班配对可回溯，确实缺卡与归属错误分开。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、employee_id、shift_date、exception_type、review_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
