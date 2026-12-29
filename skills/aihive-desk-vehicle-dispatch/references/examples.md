# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：明天三张用车申请和现有派车有没有冲突？

实际执行：按车辆与司机区间检查，并留出用户指定缓冲。

验收：每个冲突关联申请号，未确认返程时间单列。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：维修中的车不要派，整理一版可确认的派车单。

实际执行：从可用资源排除停用时段，列待调度确认选项。

验收：维修车辆未被安排，草稿未对外发送。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、vehicle_id、driver_code、trip_start、trip_end、source_ref。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
