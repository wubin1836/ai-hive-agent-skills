# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做PPT排版变好看，按我提供的材料输出能直接使用的结果。

实际执行：保留原文事实和逻辑，改善层级、图表和留白，交付编辑版与修改前后页面对照。 保留文本基线，统一标题、对齐和留白，在副本中编辑对象后逐页渲染。

验收：12 页内容无漏失，数字不变，有新版 PPTX 和对照预览。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：这几页字太密，改成适合投屏的版式。

实际执行：检测文字框边界，按语义拆分布局；若需增加页数先说明影响，不默认删内容。

验收：正文可编辑、投屏字号合理，拆分页与原页能对应。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

