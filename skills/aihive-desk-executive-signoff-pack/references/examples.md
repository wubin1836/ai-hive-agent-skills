# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把明天给老板签的6件事各整理一包，附简短封面。

实际执行：逐事项关联主文附件和现有审批，写明待签动作与事实来源。

验收：6包或明确缺件数，未代签也未添加批准结论。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：合同有最终版和最终版2，签批包别放错。

实际执行：比较版本标识和用户指定有效依据，冲突时列待确认。

验收：未擅选版本，原文件保持不变。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、signoff_item_id、main_document_ref、requested_action、pack_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
