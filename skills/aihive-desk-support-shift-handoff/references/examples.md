# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：今晚交班，帮我整理还没处理完的客服问题。

实际执行：按工单最新状态筛选未结事项，提取已承诺回复时间与缺失材料，输出交接清单。

验收：每项有工单链接和下一步，已完成问题不重复列成待办。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这位客户开了两个工单，交接时别处理两遍。

实际执行：关联同订单工单，保留各自状态，提示合并候选和可能冲突的承诺。

验收：不擅自关单，交接人能看到两个工单及关联原因。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、ticket_id、waiting_for、handoff_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
