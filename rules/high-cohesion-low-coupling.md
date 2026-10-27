# 高內聚、低耦合（High Cohesion, Low Coupling）

## 白話解釋

把系統想像成一間公司：接待人員負責接待、會計負責帳目、主管負責協調。每個角色專注自己的職責（高內聚），並透過明確的方式合作，不需要知道其他人的全部細節（低耦合）。

## 技術定義

- **Cohesion（內聚性）**：模組內部的程式碼是否共同服務一項清楚的職責或業務能力。
- **Coupling（耦合性）**：模組之間的依賴程度，尤其是一方內部修改引致其他模組連帶修改的風險。

**目標：高內聚、低（不必要的）耦合，而非零依賴。**

## 搭配使用的原則

| 原則 | 實際意義 |
| --- | --- |
| Separation of Concerns (SoC) | 按不同的責任與變動原因分開程式碼 |
| Information Hiding | 隱藏易變的資料結構與實作細節 |
| SRP | 一個元件應有清晰的變動原因 |
| DIP / ISP | 在有價值的情況下依賴穩定合約，避免臃腫介面 |
| KISS | 選擇最容易理解且滿足需求的方案 |
| DRY | 抽出真正重複的知識與業務規則，不盲目合併相似程式碼 |
| YAGNI | 不為假設中的未來需求預先設計 |

## 重構時的判斷問題

1. 這個 Class / Module 的主要業務目的能否用一句話說明？
2. 相關業務規則是否被拆散在 Controller、Delegate 與 Repository？
3. 修改一項業務規則，是否必須同步修改許多無關模組？
4. 是否有模組直接操作另一個模組的私有實作細節？
5. Interface、Factory、Adapter 的存在是否帶來實際價值？
6. 可以在不啟動完整系統的情況下測試核心業務規則嗎？

## 好的邊界（Java + Flowable + MySQL 範例）

- `CaseController`：處理 HTTP 輸入與輸出，委派用例。
- `CaseApplicationService`：協調案例建立、授權、交易與工作流程啟動。
- `CaseValidator`：封裝案例註冊的核心驗證規則。
- `CaseRepository`：負責案例資料存取。
- `CaseWorkflowGateway` / `CaseWorkflowService`：隔離 Flowable API 的特定細節（只在有需要時引入）。

**注意：** Application Service 負責協調多個步驟是正常的；不能單憑它依賴多個元件就判定為 God Class。應檢查它是否同時包含大量不相關的實作細節。

## 常見反模式

- God Class：一個類別同時處理驗證、SQL、工作流程、通知等完整實作。
- Circular Dependency：Service A 依賴 B，而 B 又依賴 A。
- Shared Mutable Global State：多模組修改同一個可變全域狀態。
- Leaky Abstraction：Controller 需要知道 Flowable 內部變數或資料表配置。
- Overengineering：為每個類別建立 Interface / Factory，增加維護成本卻沒有實質收益。

## 驗收標準

- 清楚說明每個變更改善了哪項職責或依賴。
- 未改變 API、工作流程、資料結構與既有業務行為。
- 有對應測試；不能執行時要列明原因與風險。
