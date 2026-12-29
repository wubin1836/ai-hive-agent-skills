# 变量输入格式

根对象包含非空tokens对象和可选migrations对象。每个变量：type、value；额外说明字段不会进入CSS。支持：

| type | value |
|---|---|
| color | #RGB、#RGBA、#RRGGBB、#RRGGBBAA、transparent、currentColor |
| dimension | 数字加px/rem/em/%/vh/vw/ch，例如8px或1.5rem |
| fontFamily | 逗号分隔的字体名；引号须配对；不支持字体名内嵌逗号 |
| fontWeight | 1–1000整数、normal或bold |
| number | 有限整数/浮点数，不接受布尔值 |

整个value为{color.brand}时是别名，必须与目标同类型。ID由小写字母起始，后接小写字母、数字、点或连字符分段，最多64字符。点变成连字符，增加--aihive-前缀；因此a.b与a-b会碰撞并拒绝。

migrations把用户指定旧CSS变量名映射到新token ID。此文件不声明符合完整W3C Design Tokens格式。转换和迁移清单均离线生成，不改用户源码。
