# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：用本月入离职表更新花名册，给我月底在职数。

实际执行：按生效日期应用异动，保留更新前后及人数勾稽。

验收：未来离职不提前移除，月底人数可由明细复算。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：花名册里同一个人出现在两个部门，查一下。

实际执行：以工号追踪调岗记录和生效日期，列真实冲突。

验收：不凭姓名删人，无法确定归属时保留待确认。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、employee_id、effective_date、department_code、employment_state、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
