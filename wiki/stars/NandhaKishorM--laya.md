---
title: "laya"
slug: NandhaKishorM--laya
type: repo
status: verified
source_url: "https://github.com/NandhaKishorM/laya"
source_platform: github
author: "NandhaKishorM"
published: "2026-09-18"
captured_at: "2026-12-18T07:06:00Z"
captured_by: "routine:github-stars-sync"
canonical_id: "github:NandhaKishorM/laya"
engagement: "stars=36416 forks=3263"
tags: ["decision-model", "classification", "routing", "calibration", "multilingual", "jev", "pytorch"]
related: []
needs_manual_text: false
---
## 摘要

Laya 係一個「非自回歸」嘅決策引擎，用一次 forward pass 就對任何文字（亦支援圖片、音訊、影片）作出有型別嘅決定，例如多選一、打分或者係／否，唔會生成文字。佢將每個候選答案當成一個「山谷」，輸入就好似一粒粒子滾落去最深嗰個山谷，落咗邊度就係答案同機率。每個答案都附帶校準過嘅機率、conformal 預測集同 `abstain`（寧願唔決定）、`unbound`（輸入同見過嘅資料好唔同）旗標，亦有 `route`（auto／review）俾 workflow 判斷。README 話支援 73,728 tokens 上下文、100 幾種語言，可以接 0.8B 至 27B 任何 LLM 做 reader，並喺 banking77 上喺 4B reader 達到 87.5% 準確度。安裝只需 `pip install -U laya`，再用 `laya.Agent().predict(...)`。

## Key facts

- **Repo**: [NandhaKishorM/laya](https://github.com/NandhaKishorM/laya)
- **Stars**: 36416 | **Forks**: 3263
- **Language**: Python
- **License**: Apache-2.0
- **Last push**: 2026-12-18
- **Install**: `pip install -U laya` (Python 3.10+); extras for HTTP server, MCP, LangChain, ONNX, images, audio
- **Usage**: `laya.Agent(vegaml=True).predict(text, {"department": {"type": "choice", ...}})`; gate on `route`, not on a confidence number
- **Models**: Hugging Face `convaiinnovations/laya`; docs at nandhakishorm.github.io/laya

## 點解值得留意

對 Jeff 嘅 agent workflow 嚟講，好多步驟其實只係「分類、路由、要唔要人手覆核」，用 LLM 生成文字又慢又貴又難預測。Laya 提供有校準機率同 abstain 嘅單次決定，可以做 triage、內容分流或者 routine 入面嘅 gate。佢同 vault 已有嘅 Jev／TypeSafe 決策模型題材相近，值得拎嚟比較。留意 README 數字係作者自報，用落自己資料前要自行校準。

## Source

- URL: https://github.com/NandhaKishorM/laya
- Created: 2026-09-18
- Reader: raw.githubusercontent.com README + Jina Reader (GitHub API JSON)

## Related

