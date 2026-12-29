# 本地交付检查

需要Python 3.10+。只对用户指定的文件工作，不连接任何服务。命令在Skill根目录执行，路径换成实际已产出的文件。

```bash
python3 scripts/delivery_tools.py inspect output/result.png
python3 scripts/delivery_tools.py manifest output/result.png output/result.mp4 --output output/delivery.json
python3 scripts/delivery_tools.py --help
```

检查文件存在、SHA256和大小。PNG/GIF只读签名及尺寸；PDF只识别签名，不能证明遮盖脱敏安全；DOCX/PPTX/XLSX检查必要包部件和主XML可解析，不是完整Office合法性校验，更不代表版式正确。视频音频有ffprobe时检查元数据，没有则明确只完成哈希检查；不进行完整解码。其他类型仅检查存在和哈希。

必须用对应工具另行打开、解码、渲染或运行实际成品，并按主流程验收内容与业务含义。检测报告不是图片生成、文档转换、视频剪辑或发布的成功证明。输出路径已存在时拒绝覆盖；输出清单包含文件名和哈希，仍应仅在批准范围分享。

compile-prompts只做本地变量替换，需要UTF-8模板中的{{field}}和JSON行对象数组。1–10000行、唯一id、字段齐全且值为字符串或有限数字；不执行单元格内容。产物是提示词清单，不是模型API参数、远端任务或媒体成品。
