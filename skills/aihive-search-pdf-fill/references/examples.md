# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做PDF填空，按我提供的材料输出能直接使用的结果。

实际执行：识别真实表单域，按授权数据填写副本；签字只放用户明确授权的签名，不冒充认证电子签。 读取字段并映射数据，填到副本后检查外观和字段值，不触发提交按钮。

验收：所有必填项可核对，文件重开显示正常，未提交未签名。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：用表格批量填写 20 份 PDF 申请表。

实际执行：先验一个样例的选项与字体，再逐条填写独立副本，记录字段缺失和失败。

验收：成功数对应输出文件，长文本无溢出，重复姓名不覆盖文件。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

