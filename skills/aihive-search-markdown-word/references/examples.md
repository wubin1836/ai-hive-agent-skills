# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做Markdown导出Word，按我提供的材料输出能直接使用的结果。

实际执行：映射标题、列表、表格和代码块，声明无法无损表达的内容，交付真实目标格式并打开验证。 解析本地图片引用，用可用转换工具生成真实 DOCX，重开并检查图表与分页。

验收：图片无断链、标题层级保留，交付 DOCX 和损失清单。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：把 Word 文档转成适合版本管理的 MD。

实际执行：导出正文、列表和表格，提取授权内嵌图片为附件，使用相对路径。

验收：MD 可预览，附件齐全，精确分页及修订等无法保留内容明确列出。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

