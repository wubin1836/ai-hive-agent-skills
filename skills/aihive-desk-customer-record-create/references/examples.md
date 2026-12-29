# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把展会上这批名片整理成客户建档表，已有客户别重复。

实际执行：提取名片公开业务字段，对照已有客户ID和联系方式，标记同名但证据不足的记录。

验收：新增与疑似重复分开，所有字段能回到指定名片。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：把咨询表整理成CRM导入文件，保留来源。

实际执行：按真实模板映射咨询需求和来源渠道，将缺少必填公司名的条目放入异常表。

验收：可导入批次符合字段要求，异常没有用假公司名补齐。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、customer_id、company_name、import_action。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
