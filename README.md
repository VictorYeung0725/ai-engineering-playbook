# AI Engineering Playbook

> 可重複使用的 AI Coding Agent 規則、提示詞與軟體工程最佳實踐（繁體中文）。

這個 Repository 協助 AI Coding Agents（Codex、Claude Code、Cursor 等）以**高內聚、低耦合、清晰的職責分工**改善程式碼，並以**既有行為不變**作為重構的核心約束。

## 核心設計原則

- **High Cohesion（高內聚）**：同一業務目的的邏輯集中在合適的模組。
- **Low Coupling（低耦合）**：避免依賴其他模組易變動的內部實作。
- **Separation of Concerns（關注點分離）**：分清 API、業務、工作流程與資料存取的職責。
- **Information Hiding（資訊隱藏）**：隱藏實作細節，只公開必要、穩定的合約。
- **SOLID / KISS / DRY / YAGNI**：務實採用，不為了設計模式而增加不必要的抽象。

## 文件索引

| 分類 | 文件 | 用途 |
| --- | --- | --- |
| Rules | [高內聚與低耦合](rules/high-cohesion-low-coupling.md) | 可跨專案使用的架構設計原則 |
| Prompts | [重構 Agent Prompt](prompts/code-refactoring.md) | 指示 Agent 先分析、後批准、再逐步修改 |
| Stacks | [Java + Flowable + MySQL](stacks/java/flowable-mysql.md) | 特定技術的流程及資料一致性約束 |
| Checklists | [重構檢查清單](checklists/refactoring-checklist.md) | 實作前後的品質檢查 |

- [八個開發技能與安裝指南](skills/README.md)

## 使用方法

1. 將相關 Markdown 文件提供給 AI Agent，或複製到其可讀取的專案工作區。
2. 告訴 Agent 先閱讀 `rules/`、`prompts/`，以及適用的 `stacks/`。
3. **第一階段只分析，不允許直接修改原始碼。**
4. 批准計畫後，分小批修改，執行實際測試，並依 `checklists/` 驗證。

> 不同工具不一定自動讀取本 Repository。必須明確提供檔案或設定該工具所支援的 Agent Rules。

## 指令示例

```text
請先閱讀 rules/high-cohesion-low-coupling.md、prompts/code-refactoring.md
以及 stacks/java/flowable-mysql.md。先分析目前專案及前五項重構機會，
提出風險與驗證計畫。未經我批准，不要修改任何程式碼。
```

## 原則

- 避免過度設計（Overengineering）與不必要的重寫。
- 不要認為類別、介面或 Layer 越多就越好。
- 以實際程式碼與測試結果支持所有結論。
- 不要將機密、金鑰、公司內部程式碼提交至公開 Repository。
