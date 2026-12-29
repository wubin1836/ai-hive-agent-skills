# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做开会录音整理，按我提供的材料输出能直接使用的结果。

实际执行：真实转录后区分决定、讨论和待确认项，负责人未说不能猜，保留时间码供回查。 用可用 ASR 实际转写，回听关键决策，保存带时间戳纪要及任务 CSV。

验收：每条决策有来源，没明确负责人的待办留待确认，不能转写时不编纪要。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：这是逐字稿，做成正式 Word 会议纪要。

实际执行：按段号提取议题和已确认决定，调用宿主文档工具实际生成 DOCX，重开并检查布局。

验收：原稿段号可追溯，讨论不当作决议，交付可编辑 DOCX。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

