# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做Word自动排版，按我提供的材料输出能直接使用的结果。

实际执行：使用原生标题样式、分页和目录字段，区分域更新需要Office，检查渲染和可编辑结构。 创建标题样式与分节，保存真实 DOCX，在可用 Office 环境更新目录并渲染逐页检查。

验收：目录能定位正文，页码正确，Word 可编辑且有检查记录。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：做一份 A4 会议议程文档。

实际执行：按给定内容生成正文与议程表，设页面和表格宽度，保存并检查打印版式。

验收：交付真实 DOCX，无跨页截断，未给出的参会信息不补造。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

