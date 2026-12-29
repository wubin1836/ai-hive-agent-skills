# 两个使用场景

代码检查不代替主任务。除明确标为随包离线样例外，先按执行流程实际生成产物，再把命令里的示意路径换成真实文件；不要为通过检查创建空文件。

## 场景1

用户请求：请帮我做长文做电子书，按我提供的材料输出能直接使用的结果。

实际执行：将授权长文组织为章节、目录和样式，验证EPUB结构及阅读器显示，不伪称生成ISBN。 按指定顺序生成章节与导航，打包实际 EPUB，校验资源并在阅读器查看。

验收：目录能跳转，图片齐全，交 EPUB 和检查状态。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-1.json" --output "output/check-1.json"
```

## 场景2

用户请求：用这张已授权封面更新电子书，再检查手机阅读效果。

实际执行：替换获准封面并更新资源清单，在实际可用阅读器测试；无手机环境则明确未完成该设备验证。

验收：封面与元数据正确，目录可用，不声称未测试设备兼容。

代码参考：

```bash
python3 scripts/delivery_tools.py inspect "output/result-2.json" --output "output/check-2.json"
```

