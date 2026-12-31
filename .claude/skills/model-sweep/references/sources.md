# 官方页面清单

页面抓不到正文时，先试同一站点的 Markdown 版（地址加 `.md`）、`llms.txt` 或 `llms-full` 文本，以及英文站。方舟和百炼的公告会按批次增加，从下线公告页进入最新一批。百炼逐批公告的正文要用浏览器渲染才能读到；没有浏览器时，以模型下线总览页为准，读不到的批次记进运行记录。

## gemini-aistudio

- 弃用与关停：https://aistudio.google.com/docs/deprecations
- 模型：https://aistudio.google.com/docs/models
- 定价：https://aistudio.google.com/docs/pricing
- 更新日志：https://aistudio.google.com/docs/changelog

## gemini-vertex

- 模型版本与退役日期：https://docs.cloud.google.com/gemini/platform/models/model-versions
- 发布说明：https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- Gemini Omni 1.1 Flash Preview 退役日期（版本总表未列出）：https://docs.cloud.google.com/gemini/platform/models/gemini/omni-1-1-flash
- 定价：https://cloud.google.com/model-garden/pricing
- Veo 3.1 Fast 4K 规格交叉核对：型号卡片（https://docs.cloud.google.com/gemini/platform/models/veo/3-1-generate）仅列 720p/1080p，而官方示例（https://googlecloudplatform.github.io/genmedia-creative-studio/core/foundation-models/veo/）、型号级吞吐量规格（https://docs.cloud.google.com/gemini/platform/models/consumption-options/provisioned-throughput/supported-models）与官方定价页均包含 4K（8 秒，$0.30/s 含音频、$0.25/s 无音频）；目录以三份官方资料为准，保留此差异说明

## ark

方舟文档的正文可在 `https://ark.volcengine.com/region:cn-beijing/docs/<slug>.md` 取到。

- 模型下线公告：https://ark.volcengine.com/region:cn-beijing/docs/model-deprecation-notice.md
- 模型列表：https://ark.volcengine.com/region:cn-beijing/docs/model-list.md
- 定价：https://ark.volcengine.com/region:cn-beijing/docs/model-pricing.md
- 模型发布公告：https://ark.volcengine.com/region:cn-beijing/docs/model-release-announcement.md

## ark-agent-plan

- 支持的模型：https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-plan-overview.md
- 模型发布记录：https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-model-release.md
- 模型下线公告：https://ark.volcengine.com/region:cn-beijing/docs/agent-plan-personal-model-deprecation-announcement.md
- 全文文本（含下线公告与价格表）：https://ark.volcengine.com/llms-full/agent-coding-plan-subscriptions.txt

## ark-coding-plan

- 支持的模型：https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-plan-overview.md
- 模型发布记录：https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-model-release.md
- 模型下线公告：https://ark.volcengine.com/region:cn-beijing/docs/coding-plan-personal-model-deprecation.md

## grok

- 模型与价格：https://docs.grok.com/developers/models
- 分档价和输入图价只在各型号页的价格展开区里，要进型号页读（[Grok Imagine Image](https://docs.grok.com/developers/models/grok-imagine-image)、[Grok Imagine Image 2.0](https://docs.grok.com/developers/models/grok-imagine-image-2.0)）
- 官方聚合定价：https://docs.grok.com/developers/pricing
- 发布说明：https://docs.grok.com/developers/release-notes
- 退役迁移说明在 `https://docs.grok.com/developers/migration/<批次>` 下，每批一页（例如 <https://docs.grok.com/developers/migration/may-15-retirement>、<https://docs.grok.com/developers/migration/imagine-image-quality-nov-2>），索引页本身是 404，从发布说明里的链接进入
- 新闻页 https://x.ai/news 抓不到时，以模型页与发布说明为准

## openai

- 弃用与关停：https://developers.openai.com/api/docs/deprecations
- 模型：https://developers.openai.com/api/docs/models
- 定价：https://developers.openai.com/api/docs/pricing
- 更新日志：https://developers.openai.com/api/docs/changelog

## dashscope

- 模型下线：<https://help.aliyun.com/zh/model-studio/model-depreciation>（逐批公告在 <https://www.aliyun.com/notice/> 下）
- 模型列表：https://help.aliyun.com/zh/model-studio/models
- 新发布模型：https://help.aliyun.com/zh/model-studio/newly-released-models
- 千问图像与语音接口：[图像生成与编辑](https://help.aliyun.com/zh/model-studio/qwen-image-generation-and-editing-api-reference)、[Qwen-Audio-TTS HTTP](https://help.aliyun.com/zh/model-studio/qwen-audio-tts-http-api)、[音色列表](https://help.aliyun.com/zh/model-studio/qwen-audio-tts-voice-list)
- 第三方媒体接口：[PixVerse 文生视频](https://help.aliyun.com/zh/model-studio/pixverse-text-to-video-api-reference)、[PixVerse 图生视频](https://help.aliyun.com/zh/model-studio/pixverse-image-to-video-api-reference)、[PixVerse 参考生视频](https://help.aliyun.com/zh/model-studio/pixverse-reference-to-video-api-reference)、[Vidu 图像生成](https://help.aliyun.com/zh/model-studio/vidu-image-generation-api-reference)、[Vidu 图生视频](https://help.aliyun.com/zh/model-studio/vidu-image-to-video-api-reference)、[Vidu 参考生视频](https://help.aliyun.com/zh/model-studio/vidu-reference-to-video-api-reference)
- 新媒体调用契约：[HappyWan 视频](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)、[Kling 图像生成](https://help.aliyun.com/zh/model-studio/kling-image-generation-api-reference)、[Kling 长图生成](https://help.aliyun.com/zh/model-studio/kling-long-image-generation-api-reference)
- 定价：https://help.aliyun.com/zh/model-studio/model-pricing（WebFetch 会截断正文，用 `curl` 读原文）
- 上下文缓存计价：https://help.aliyun.com/zh/model-studio/context-cache（注意型号级例外，先查公开型号卡片，如 [Qwen4-35B-A3B](https://help.aliyun.com/zh/model-studio/qwen4-35b-a3b)；仍只见于控制台的价格不写入）

## minimax

- 模型下线说明与历史模型：https://platform.minimax.cn/docs/faq/models
- 模型发布记录：https://platform.minimax.cn/docs/release-notes/models.md
- 接口总览（国际站）：https://platform.minimax.io/docs/api-reference/api-overview
- 定价：https://platform.minimax.cn/docs/pricing/overview.md

## minimax-coding-plan

- 套餐模型：https://platform.minimax.cn/docs/m-plan/intro.md
- FAQ：https://platform.minimax.cn/docs/m-plan/faq.md
- 旧 Token Plan：https://platform.minimax.cn/docs/m-plan/token-plan-notice.md

## kling

- 文档索引：<https://klingai.com/document-api/llms.txt>
- 接口更新：https://klingai.com/document-api/updates/api.md
- 定价：<https://klingai.com/document-api/pricing/base/video.md>、<https://klingai.com/document-api/pricing/base/image.md>

## vidu

- 文档索引：https://platform.vidu.cn/docs/llms.txt
- 模型对照：https://platform.vidu.cn/docs/overview/model-map.md
- 定价：https://platform.vidu.cn/docs/overview/pricing （另核对 Markdown 版 https://platform.vidu.cn/docs/overview/pricing.md，两版口径可能不同；中国区官方 API 计价以 `pricing.md` 为准）
- 更新公告：https://platform.vidu.cn/docs/api-reference/updates.md

## agnes

- 文档索引：<https://wiki.agnes-ai.com/llms.txt>
- 定价：https://wiki.agnes-ai.com/en/docs/pricing.md

## 其他内置文本厂商与套餐

核实生命周期信号涉及的型号，并核对各渠道清单。

- Anthropic：https://platform.claude.com/docs/en/about-claude/model-deprecations
- DeepSeek：<https://api-docs.deepseek.com/updates>、<https://api-docs.deepseek.com/zh-cn/quick_start/pricing.md>（中国区价格）
- Moonshot（Kimi）：https://platform.kimi.com/docs/models.md 、[定价](https://platform.kimi.com/docs/pricing/chat)（Markdown 版表格为空，读取 HTML 中的型号和单价）
- Kimi Code：https://www.kimi.com/code/docs/kimi-code/models.html 、https://www.kimi.com/code/docs/kimi-code/whats-new.html
- 智谱：<https://docs.bigmodel.cn/cn/guide/start/model-overview>（没有独立的下线公告页，弃用信息写在各模型页）
- 智谱 Coding Plan：https://docs.bigmodel.cn/cn/coding-plan/overview.md
- 小米 MiMo 模型发布、按量价格与 Token Plan：https://mimo.mi.com/docs/en-US/updates/model.md 、https://mimo.mi.com/docs/en-US/price/pay-as-you-go.md 、https://mimo.mi.com/docs/en-US/price/token-plan.md

## 推理强度

- 方舟（含档位映射）：https://ark.volcengine.com/region:cn-beijing/docs/deep-thinking.md
- DeepSeek：https://api-docs.deepseek.com/guides/thinking_mode
- 百炼：https://help.aliyun.com/zh/model-studio/deep-thinking
- 智谱：https://docs.bigmodel.cn/cn/guide/capabilities/thinking
- Kimi：https://platform.kimi.com/docs/api/models-overview.md
- Grok：https://docs.grok.com/developers/model-capabilities/text/reasoning
- Claude：https://platform.claude.com/docs/en/build-with-claude/effort
