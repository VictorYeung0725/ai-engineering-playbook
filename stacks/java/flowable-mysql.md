# Java + Flowable BPMN + MySQL 指引

## 目標

保護 **API / Business / Workflow / Persistence** 的清晰邊界，同時保持工作流程和資料一致性。

## Java 職責分離

- Controller：接收與回應 HTTP，做請求格式驗證，呼叫 Application Service。
- Application Service：協調用例與適當交易範圍；不要把大量 SQL 和 Flowable API 細節混在此處。
- Domain / Business Rules：封裝核心業務決策，儘可能獨立測試。
- Repository：隔離 SQL / MySQL 存取細節；不混入無關業務規則。
- Flowable Integration：封裝必要的 Workflow API 操作、Delegate / Listener 轉接。

此分類是**參考邊界，不是必須增加五層架構**。

## Flowable 核心限制

- 先追蹤 Process Definition Key、BPMN Activity ID、Delegate Expression / Bean Name、Task Listener、Execution Listener 與 Process Variable 的使用。
- 不任意重命名會影響已部署定義、已執行 Process Instance 或歷史資料的鍵值。
- 注意 Task Assignee / Candidate Group、完成任務條件、Gateway Decision、Business Key 的既有行為。
- JavaDelegate 應聚焦流程整合；複雜可重用業務規則適合委派給領域服務。
- 變更流程之前，確認已有執行中實例、版本化、部署及遷移策略。
- 檢查非同步節點、Job Executor、Retry 與交易提交時機；跨非同步界線不能假設單一 DB Transaction。

## MySQL 與資料一致性

- 先識別資料模型、Repository、SQL、Schema 約束與既有 Migration 策略。
- 未獲批准，不變更 Schema、清除資料或修改關鍵 SQL 語意。
- 驗證 Transaction Manager、DataSource、Rollback 規則及 Flowable 的實際配置。
- 若 Flowable 與業務資料使用不同交易管理器或外部服務，須明確分析失敗恢復、一致性與補償方案。
- 尊重 Idempotency（防止重覆執行）、Concurrent Updates 及 Retry 行為。

## 測試建議

- Unit Tests：業務規則、輸入驗證、狀態轉移條件。
- Integration Tests：MySQL SQL 行為與交易回滾，必要時以 Testcontainers 建立具代表性的環境。
- Workflow Tests：BPMN 路徑、Task Assignment、Delegate 交互、Process Variable、Retry。
- Regression Tests：API 回應、權限、錯誤情境，以及歷史與執行中 Process Instance 相容性。

## 重要提醒

**不能只因為將 Service 拆成多個 Class，就斷言 Transaction 或 Coupling 問題已經解決。** 需要根據實際呼叫流程及配置驗證。
