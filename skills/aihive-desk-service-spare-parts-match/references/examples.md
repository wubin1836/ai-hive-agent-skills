# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：客户丢了吸尘器配件，按这个型号找原配件号。

实际执行：核对完整型号和厂家配件表，列出原配件号及适用版本，缺版本信息时保留待补。

验收：候选都有来源，没有凭照片相似认定兼容。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：旧配件停产了，资料里有没有批准替代型号？

实际执行：仅检查获准替代映射，保留变更通知和限制，未找到时明确无证据。

验收：不自创替代关系，没有下单或联系客户承诺补发。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、device_model、part_id、compatibility_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
