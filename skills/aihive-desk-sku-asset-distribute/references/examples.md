# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：把四种颜色的杯子素材分给三个店铺，各做一份上传包。

实际执行：以颜色SKU匹配实物图，按各店模板组织副本和顺序，单独报告无法确认颜色的照片。

验收：每店有对应包和映射表，疑似错色图不进入可上传批次。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：大号小号共用场景图，但规格图必须分别放。

实际执行：按用户规则复用场景图，尺寸图分别核对参数与SKU，记录一图多用关系。

验收：规格图未串号，共用规则和所有去向可追溯。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、sku、asset_role、target_channel。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
