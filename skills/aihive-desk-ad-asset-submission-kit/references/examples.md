# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把已批准的三版广告整理成投放同事能交审的包。

实际执行：按渠道模板核对三版文件规格和落地地址，关联证明材料并列出缺少版本。

验收：每版素材有明确去向和缺件状态，没有启动广告。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：平台说素材太大，帮我指出哪些文件不符合交审要求。

实际执行：用真实文件大小对照当前限制，标出超限文件与原规格，交付处理建议。

验收：检查有实际大小依据，未擅自压缩覆盖或重新提审。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、campaign_id、asset_id、submission_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
