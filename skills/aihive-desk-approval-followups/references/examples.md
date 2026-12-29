# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把超过三天没动的采购审批列出来，先给我催办稿。

实际执行：按确认计时规则筛选有效待办，按责任人生成草稿。

验收：已撤回不列入，发送状态明确为未发送。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这个流程有三人会签，别只显示一个人。

实际执行：保留并行节点与各自状态，区分已办和待办参与人。

验收：会签待处理范围完整，不把节点批准等同全流程通过。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、process_id、current_node、assignee_code、node_entered_at、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
