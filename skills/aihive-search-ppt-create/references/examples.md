# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做自动做幻灯片，按我提供的材料输出能直接使用的结果。

实际执行：从资料提取可核验内容，生成真正可编辑的演示文件，实际渲染检查而不是只给PPT大纲。 读取提纲和附件，实际创建 8 页原生对象 PPTX，保存后逐页渲染并修复布局。

验收：交付可打开的 PPTX、8 页预览，数字有来源，未提供的业绩不补写。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：用这段课文做一份可编辑课件。

实际执行：提炼学习目标、例题和总结，用原生文本及图形排版；仅使用用户已有或获准的配图。

验收：正文和题目可修改，答案不冒充原文，所有页面完成检查。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

