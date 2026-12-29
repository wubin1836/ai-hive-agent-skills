# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：检查下周排班，有人重叠上班或岗位没人吗？

实际执行：按班次区间检查人员重叠及各时段岗位覆盖。

验收：所有缺口带具体时段，不以整日人数掩盖半天空岗。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：小张请假了，找出要调整的班次。

实际执行：使用员工编号连接获批请假，列受影响班次和有资格的候选空档。

验收：交付待确认选项，不直接换班或对外发通知。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、employee_id、shift_start、shift_end、conflict_code、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
