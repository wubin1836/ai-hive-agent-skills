# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做PPT翻成英文，按我提供的材料输出能直接使用的结果。

实际执行：保持图表与布局，翻译后处理文字膨胀、术语和嵌图文本，逐页检查可读性。 按页对象提取翻译并回填原表格，使用英文术语表，保存后检查译文长度。

验收：英文 PPTX 可编辑，表中数字单位不变，原译对应完整。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：做一份双语演示文稿，不要导出演讲备注。

实际执行：只读取约定页面正文，设计双语文本布局，备注排除并单列范围说明。

验收：正文双语完整，无备注泄露，逐页预览可读。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

