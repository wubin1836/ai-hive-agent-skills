# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把我A店商品整理成B平台导入格式，先不要发布。

实际执行：读取B模板转换商品字段，保留源商品ID并列出必须重选的类目与资质。

验收：生成可验证导入草稿，未发布且不能迁移字段清楚列出。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：搬家上次中断了，帮我准备剩下的商品。

实际执行：根据原任务映射核对已创建草稿与回执，只准备未完成项，未知项先查目标。

验收：已成功商品不重复创建，缺少连接时不声称已在线核对。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、source_product_id、target_draft_id、migration_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
