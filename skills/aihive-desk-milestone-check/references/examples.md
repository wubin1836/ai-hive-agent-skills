# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：核对项目节点，哪些前置没完成却说能按时上线？

实际执行：按已提供依赖检查状态与时间，并列缺证据节点。

验收：每条冲突连接前后节点，不猜完整项目网络。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：上月基线和这次预测日期不同，给我列差异。

实际执行：分别保留基线、获批调整和预测日期，计算偏差。

验收：预测变更不被写成已批准延期。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、milestone_id、baseline_date、forecast_date、evidence_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
