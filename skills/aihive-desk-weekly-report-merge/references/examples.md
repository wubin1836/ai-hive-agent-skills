# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把八个人的周报合成一份部门周报，不要重复写项目。

实际执行：按任务编号归并来源，将完成、阻塞和计划分别汇总。

验收：每项可回查作者和原文，重复金额未重复计算。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：甲写已完成，乙写待验收，这个项目怎么汇总？

实际执行：同时记录交付自报与验收状态，标需要确认的差异。

验收：不擅自统一成全部完成，冲突和证据明确。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、project_id、task_id、reported_state、evidence_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
