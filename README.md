# 誰來監督看腦出血的 AI？——EMM 論文評讀 Wiki

北醫 臨床醫學研究所博士班 一年級 鄭為遠｜課程：臨床基因數據分析與生物資訊應用

- 論文：Fang Z, et al. Automated real-time assessment of intracranial hemorrhage detection AI using an ensembled monitoring model (EMM). *npj Digital Medicine* 2025;8:608. doi:[10.1038/s41746-025-02007-0](https://doi.org/10.1038/s41746-025-02007-0)（CC BY-NC-ND 4.0）
- 線上版：https://g167114005.github.io/emm-ich-wiki/

## 內容
導讀 2 頁、論文頁 1 頁、觀念頁 6 頁、議題頁 4 頁、證據頁 2 頁。規則見 `AGENTS.md`，已知限制見 `wiki/log.md`。

## 重建
```
python tools/calc.py         # 由原文個案數重算指標
python tools/lint.py         # 檢查出處、數字、連結（需要 raw/ 內的原文與摘要）
python tools/build_site.py   # 產生網頁（pip install markdown）
```
`raw/` 不進版控。原文圖片因授權不得改作，沒有轉載。書目與摘要取自 PubMed。內容由 AI 協助產生，請以原文為準。
