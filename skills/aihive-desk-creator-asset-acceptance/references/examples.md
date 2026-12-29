# 使用场景与代码

主流程由桌面Agent实际处理获准材料，下面代码只做任务中间台账预检，不代替主流程或授权。

## 场景1

用户请求：达人交了五条视频，按这份交付清单检查缺什么。

实际执行：核对五个文件版本和时长，实际检查指定产品露出，标出缺字幕片段与授权文件缺项。

验收：问题有时间码，不把没约定的审美偏好判为违约。

可直接运行的虚构小样（不联网、不会执行业务）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

应返回structure_pass，表示样例结构合格，不表示用户业务已完成。

## 场景2

用户请求：这是返修版，看看上次要求改的三处完成没。

实际执行：按旧返修项逐条检查新版本，记录已修、未修和无法验证，保留两版对应。

验收：每处状态有新片证据，没有把文件名v2当修复证明。

按主流程生成真实台账后再运行（不能用空文件冒充交付）：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

output目录和review-records.csv应来自实际执行；报告必须使用新路径避免覆盖。业务验收仍按上述要求执行。

## 本任务台账字段

record_id、source_ref、asset_id、asset_version、acceptance_status。保留原始编号，source_ref填实际证据位置。示例字段可以作为中间表；写入业务平台前必须适配其真实字段协议。
