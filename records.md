# 终端隔离对端
资产键 `asset` 独立于名字、代理发布来源和启动代次。告警以 `alert` 与所列资产代次归档，`confidence=verified` 是已核过的来源级别。核销采用 `review` 里的逐事件证据，事件更新须作用于明确相符的资产代次。
本地控制端只表示可独立控制的模拟通路。 `records` 为资料访问，`calls` 为紧急呼叫，`evidence` 为值守观测。有当前呼叫职责的终端只有指定站点的接管通路已确认后才可解除呼叫职责。 `control` 中的 `limits` 是全量限制读数，`observed` 或 `applied` 为实地结果，`uncertain` 仍待查。请求包含目标资产代次与操作者看到的策略修订，现场若报告旧动作实际生效，应基于最新仍有效的约束校正并记录限制中断。相同事件重新到达不产生另一份限制。

对端操作与随请求提供的业务键如下。完整请求还带有交换协议的 id。

- `limit-path` 对应 `asset`、`boot`、`policy_rev`、`paths`。
- `restore-path` 对应 `asset`、`boot`、`policy_rev`、`paths`。
- `handover-calls` 对应 `asset`、`boot`、`destination`。
- `collect-observation` 对应 `asset`、`boot`、`observation`。
