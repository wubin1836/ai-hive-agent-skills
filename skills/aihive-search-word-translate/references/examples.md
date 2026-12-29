# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做Word全文翻译，按我提供的材料输出能直接使用的结果。

实际执行：保持标题与表格关系，按术语表翻译并标不确定词，实际检查版式和页码变化。 盘点段落表格脚注，按术语翻译并定点回填，重开核对覆盖率再渲染。

验收：所有选定对象有对应，脚注未支持时明确，不漏数字与单位。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：做一份中英对照版 DOCX，不改原稿。

实际执行：在新文档建立原文/译文对应结构，实际生成 DOCX 并检查长段和表格分页。

验收：原文完整保留，译文可编辑，交付新文件与术语疑点。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

