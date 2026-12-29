# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做网页键盘操作，按我提供的材料输出能直接使用的结果。

实际执行：静态预检加实际键盘路径，记录焦点顺序和可访问名称；缺读屏工具则标未实测。 运行静态预检，复核空alt用途与标签绑定，输出问题JSON/Markdown及未检查范围。

验收：问题能定位，空alt有上下文判断，未声称完成读屏测试。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.html" --output "output/check-1.json"
```

## 场景2

用户请求：复测这个弹窗能否只用键盘完成关闭和提交。

实际执行：在可操作浏览器检查进入/离开焦点、Tab循环、Escape和错误提示，保存实际复现记录。

验收：每条操作有结果，若浏览器不可用明确未验证，不拿静态扫描替代。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.html" --output "output/check-2.json"
```

