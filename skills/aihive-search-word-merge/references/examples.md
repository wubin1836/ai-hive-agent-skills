# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做多个Word合成一个，按我提供的材料输出能直接使用的结果。

实际执行：处理样式冲突、编号和节设置，按清单顺序合并，检查图片关系和目录结构。 按顺序合并正文及图片关系，统一标题样式，创建目录并更新页码。

验收：五章齐全，图片可见，目录页码核对，有源章节映射。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：汇编这三份报告，但保留各自页眉。

实际执行：保留章节分节与独立页眉链接关系，处理页码续编并检查章节边界。

验收：每份报告页眉正确，正文无漏项，汇编文件实际可打开。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

