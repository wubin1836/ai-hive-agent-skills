# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把今天聊天里的预约整理进草稿表，看看有没有撞期。

实际执行：提取明确服务和时段，关联现有预约，标记冲突和仅询问未确认的客户。

验收：冲突定位到资源及时段，没有向客户确认预约。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：客户把周六改成周日，别新增重复预约。

实际执行：根据原预约ID和明确改期消息生成更新预览，保留旧时间和来源。

验收：只有一条预约更新，旧记录关联完整。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、appointment_id、slot_start、reservation_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
