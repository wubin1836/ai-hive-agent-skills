# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做名单自动填文档，按我提供的材料输出能直接使用的结果。

实际执行：将行ID映射模板字段，检查缺值和错人，逐份文件命名并避免个人资料混入其他人的文档。 映射姓名、编号和日期，先产出样例，确认格式后逐行生成新 DOCX 并检查占位符。

验收：40 条对应状态明确，成功文件可打开，不覆盖同名人员文件。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把表格里的合同信息填入 Word，另存 PDF。

实际执行：先核对必填字段和金额格式，实际生成 DOCX；有渲染器才批量转换 PDF 并抽检。

验收：原文模板不改，金额逐行对应，PDF 未生成时明确失败而非仅改后缀。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

