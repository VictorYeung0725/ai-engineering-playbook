# 八個開發技能的使用與安裝

先找出需要釐清的問題。一次只選與任務相關的技能，並遵守目標專案的規則。

| 工作 | 技能 | 希望看到的結果 |
| --- | --- | --- |
| 決定哪些需求值得做 | `vision` | 目標使用者、成功條件與排除範圍 |
| 梳理跨頁流程 | `feature-mapping` | 主要路徑、分支與中斷點 |
| 釐清一條規則 | `example-mapping` | 正常、邊界與失敗案例，列明待決問題 |
| 確認操作結果 | `system-behavior` | 外部可見的結果、狀態變化、重試規則 |
| 劃分系統職責 | `architecture` | 責任邊界、依賴方向及取捨 |
| 設計測試 | `test-design` | 可重現錯誤、驗證修復的測試 |
| 檢查函式與類別 | `code-smell` | 具體位置、影響與最小改善建議 |
| 檢查跨模組設計 | `design-smell` | 重複職責、循環依賴與調整方案 |

## 實例

> 請用 example-mapping 拆解「使用者按兩次收藏只會新增一筆」。分開已知規則與待確認事項，再用 test-design 提出可重現問題的測試。先分析，暫時不要修改程式。

測試時模擬首次寫入成功但回應遺失，再送出同一請求。重新讀取後應只有一筆。若離線時能否排隊仍未確認，應保留為問題。進行重構前，沿用[重構檢查清單](../checklists/refactoring-checklist.md)。

## 在另一個專案安裝

使用 Python 3.9 或以上版本，從本手冊根目錄執行。下例假設目標專案在相鄰的 `my-project` 資料夾。請先調整路徑。若已有來源副本，可直接使用相同版本。

```sh
git clone https://github.com/sirius-cc-wu/sirius-skills.git ../sirius-skills
git -C ../sirius-skills checkout --detach 4fca91aa2f8aa4bba7c0b8032f2a26bc2305e515
python3 skills/install.py ../my-project --source ../sirius-skills
```

確認預覽後執行安裝，再檢查已安裝檔案。

```sh
python3 skills/install.py ../my-project --source ../sirius-skills --apply
python3 skills/install.py ../my-project
```

程式依照[版本清單](sirius-lock.json)比對 18 個來源檔案，僅加入缺少的檔案及 `.agents/sirius-lock.json`。遇到同名但內容不同的檔案會停止。既有的 `AGENTS.md` 和 `skills-lock.json` 保持原樣。從目標根目錄開啟 Codex，使用 `/skills` 確認清單。

來源為 [Sirius Wu 的技能集](https://github.com/sirius-cc-wu/sirius-skills/tree/4fca91aa2f8aa4bba7c0b8032f2a26bc2305e515/skills)。其他技能的連結僅供參考。升級前先比較來源與本地差異，審閱變更後再更新清單。比對檔案只能確認版本一致，仍需自行檢視內容。
