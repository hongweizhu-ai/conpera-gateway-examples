# GPT Team / Business 状态监控

从 Conpera TeamMonitor 提取额度规则和状态汇总，改成读取本地 JSON。主窗口、次窗口和额外额度都会检查；运行状态或重置时间也可标记限额。读取失败单独归为错误，避免把缺测当正常。

Python 3.10+，在仓库根目录运行：

```bash
python3 gpt-team-monitor/monitor.py gpt-team-monitor/examples/snapshot.json
```

附带的只有合成输入。输出按正常、限额、停用、错误统计，不输出账号明细。代码通过文件输入接收已整理的配额状态，不连接账号后台。

[MIT 许可证](LICENSE)
