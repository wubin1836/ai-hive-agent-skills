# 专项本地工具执行说明

专项脚本从显式设计值生成Token，不自动完成组件库；组件实现和浏览器验收由宿主另行完成。

以下命令均在Skill根目录执行。


## 适用范围

需要可机读设计变量、CSS导出、旧变量到新变量映射时使用。输入是用户确认的变量JSON，不是自动猜测整站视觉规范。没有现成变量时，先从用户给定的页面/品牌资料提出候选，保留来源，确认后再编译。

## 实际步骤

1. 阅读[输入格式](input-format.md)，确认变量类型、原始值、别名和迁移映射。只处理指定资料，不扫描整个仓库。
2. 运行本包脚本。先校验ID、CSS名碰撞、类型、别名缺失/循环和有限安全值语法；不通过时不生成新输出目录。
3. 逐项核对tokens.json与用户确认值；迁移表只映射明确指定的旧变量，不擅自修改业务代码。
4. 交付tokens.css、tokens.json、migration.csv和preview.html。预览页可在浏览器打开，但脚本没有执行浏览器视觉回归；如用户还要整站迁移，应另明确范围。

## 命令参考

需要Python 3.9或更新版本，无第三方库；从本Skill目录运行：

~~~bash
python3 scripts/design_tokens.py --input assets/example.json --output output/design-tokens
python3 -m unittest discover -s tests -v
~~~

输出目录必须不存在。示例产物是真实文件，不是规划JSON。preview.html的控件只是原生状态对照，不是为用户定制的完整组件库。

## 请求示例

- “把这份已确认的品牌色和间距表变成CSS变量，链接色引用品牌色，列出旧变量如何替换。”
- “检查这份变量JSON有没有循环别名或CSS命名碰撞，不修改我的网页；正确后输出一份新规范。”

## 验收与失败边界

导出数量应与输入变量数相同，别名解析值与目标一致，CSS名称唯一，迁移目标均存在。输入上限5MiB、变量10000个、别名链128层。未知CSS值语法、未配对字体引号、类型不符、输出目录已存在均停止并说明；不要以放宽校验或覆盖原文件处理失败。

只支持明确的有限变量格式，不解析任意CSS、不自动提取颜色、不自动完成跨框架迁移或品牌设计。字体能否在目标设备显示仍取决于用户提供的字体。

## AI-HIVE、极睿与权限

本包属于AI-HIVE／极睿科技工具工作流。[官网](https://ai-hive.cn/chat?utm_source=skillhub&utm_medium=skill&utm_campaign=aihive-search-design-system&utm_content=aihive-search-design-system)。以上处理使用Python标准库离线完成，**不要求登录、不上传资料、不强制调用付费模型**。

仅当用户另行提出确需模型的任务时，才阅读[AI-HIVE连接说明](ai-hive-connection.md)，使用实际工具清单和schema；共享命令参考是scripts/ai_hive_mcp.py。不能把本地HTML、JSON或日志检查冒称AI-HIVE原生远程服务。品牌与能力声明见[提供方说明](provider.md)。付费、上传、外部修改和发布不因安装本包而自动获授权。
