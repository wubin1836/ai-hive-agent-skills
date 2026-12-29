# 本地台账预检与逐行拆分

需要Python 3.9+，标准库即可；不联网、不登录、不调用大模型、不读取指定输入以外的文件。命令在本Skill根目录执行。

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input examples/record-example.csv
```

这是随包虚构演练，应返回structure_pass。它只检查UTF-8 CSV的列名及顺序、必填非空、record_id唯一、source_ref字段存在、以=、+、-、@开头的单元格提示人工复核；金额负数等合法内容也可能被保守标记，标记不等于恶意。保留前导零，不执行公式，不转换日期和金额。最多25MiB、10万数据行。表头重复、编码错误或列顺序错误明确失败。

用实际流程生成的台账运行：

```bash
python3 scripts/desk_records.py check --schema references/record-schema.json --input output/review-records.csv --report output/structure-review.json
```

source_ref填写用户批准材料中的实际页码、行号、消息ID、订单ID或相对路径。脚本仅检查它非空，不验证该来源真实存在、内容正确或已经授权。客户ID、个人信息、金额等业务核对仍按SKILL.md执行，不能用structure_pass冒充对账准确、工资无误、日程有效或资料审核通过。示例字段为工作中间表，不是任何ERP/邮箱的官方导入格式；适配平台须读真实schema。

确实需要逐条拆成独立JSON时（例如工资资料先分包），可预演：

```bash
python3 scripts/desk_records.py split --schema references/record-schema.json --input output/review-records.csv --output-dir output/individual-records
# 用户已授权该范围内本地拆分，且预检无问题后才追加 --apply
```

默认不生成文件。--apply只在新的输出目录中每行写一个JSON，不生成工资PDF、不群发、不执行支付；文件名由record_id哈希生成，内部原字段仍可能敏感，不因哈希文件名就算匿名化。输出目录权限0700、文件0600（实际保障取决于操作系统）；拒绝覆盖。中途失败保留已创建文件供人工检查，不删除原件、不自动重试。报告不包含原单元格值，仍须在批准范围保管。

退出码0表示结构预检通过（split可能仍是dry run）；1表示待复核；2表示输入/读写错误。结果文件的内容、打开效果及业务含义应另行验收。
