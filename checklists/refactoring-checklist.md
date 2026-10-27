# 重構檢查清單（Refactoring Checklist）

## 分析前

- [ ] 確認重構範圍與維持不變的外部行為。
- [ ] 理解主要 API → Service → DB / Flowable 執行路徑。
- [ ] 確認 Flowable 定義、Process Variables、Task Assignment、交易配置。
- [ ] 檢查既有測試、編譯及部署方式。
- [ ] 列出現有 Class 的具體問題，而非憑印象推測。

## 計畫審核

- [ ] 每個變更都有問題證據、預期效益和風險等級。
- [ ] 符合高內聚、低耦合、SoC 與資訊隱藏的精神。
- [ ] 不因追求抽象而引入多餘 Class / Interface / Layer。
- [ ] 不擅自修改 Schema、API、BPMN 合約或既有功能。
- [ ] 每一步都有可執行的驗證方法。
- [ ] 使用者已批准計畫，才開始修改。

## 實作與驗證

- [ ] 修改範圍局部、清晰、方便 Code Review。
- [ ] 編譯完成（記錄實際結果）。
- [ ] 執行相關 Unit / Integration / Regression Tests。
- [ ] API、授權、輸入驗證、錯誤回應維持不變。
- [ ] Flowable Process、Task、Gateway、Variables 行為維持不變。
- [ ] Transaction Commit / Rollback、Idempotency 與 Retry 行為已驗證。
- [ ] MySQL 資料一致性及 Schema 不受未批准修改影響。
- [ ] 有列出未能測試的項目與剩餘風險。
- [ ] 變更說明包括修改檔案、設計原因及測試證據。
