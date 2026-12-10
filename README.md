# Conpera 网关补丁与监控（脱敏版）

两项来自 Conpera 的实际工程工作：一项解决网关参数兼容问题，一项把 GPT Team / Business 额度窗口转成可读的状态统计。

| 模块 | 做了什么 |
| --- | --- |
| [Claude Code 单轮参数透传](claude-per-turn/per-turn-control.patch) | 当上游请求具备对应能力标记时，保留当前消息的 `output_config`，让该轮 `effort` 传到上游。附单元测试源码。 |
| [GPT Team 状态监控](gpt-team-monitor/README.md) | 从生产监控提取状态分类和汇总逻辑，对额度窗口、已停用状态和缺测做区分；使用合成输入。 |

## Claude 补丁基线

基于 [Sub2API v0.2.8 对应提交](https://github.com/Wei-Shaw/sub2api/tree/fd80b08c90b55edcad5b00171b53f08721d30da1)。在该版本的上游源码根目录可用 `git apply --check /path/to/per-turn-control.patch` 检查补丁。上游许可见 [LGPL-3.0](claude-per-turn/COPYING.LESSER) 与其引用的 [GPL-3.0](claude-per-turn/COPYING)。

[Conpera 项目总览（脱敏版）](https://github.com/hongweizhu-ai/conpera-portfolio)
