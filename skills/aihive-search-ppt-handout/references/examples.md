# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做幻灯片变讲义，按我提供的材料输出能直接使用的结果。

实际执行：按页提取正文、表格与可选备注，备注先确认隐私，交付实际文本讲义并保留页码。 用随包脚本导出正文与备注，检查 source-map 和 warnings，按原页编排 Markdown/HTML。

验收：原备注不漏项，隐藏页处理明确，每段能定位到幻灯片。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：给学生一份 Word 讲义，不要讲师备注。

实际执行：用 --no-notes 提取页面正文；有宿主 DOCX 工具时实际生成 Word 并渲染，没有则明确 DOCX 未完成。

验收：不导出备注，实际 DOCX 可编辑且通过检查；不以 HTML 改后缀交付。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

