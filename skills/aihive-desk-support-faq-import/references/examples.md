# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把这份售后政策做成客服系统FAQ导入表。

实际执行：按用户模板拆出问题、答案、分类和生效时间；把未写明的运费承担规则列为待确认。

验收：导入表可解析且答案可追溯；缺失规则没有补写成事实。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：旧问答和新政策冲突了，帮我准备更新批次。

实际执行：按原知识ID对照新版政策，区分更新、停用建议和未变条目，生成差异预览。

验收：每项更新有旧ID和新来源；未获授权不修改线上问答。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、knowledge_id、question、review_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
