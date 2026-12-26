# How Do You Calculate LLM API Costs Before the Monthly Bill Surprises You?

A small team launches a support chatbot on a $12-per-month plan. In staging, fifty test messages cost less than a nickel, so nobody worries about inference spend. Two weeks after launch, the provider invoice arrives at $704 for the month — with prompt caching already enabled. The code did not change and the model did not get more expensive. Real conversations are simply longer than demo prompts, every follow-up resends the transcript, and output tokens cost eight times as much as input tokens.

LLM pricing looks abstract because it is quoted per million tokens, a unit nobody sees on a screen. A single request is fractions of a cent, which makes it easy to treat cost as an afterthought until thousands of requests a day turn those fractions into a line item that decides whether your product is profitable. This guide gives you the exact formula, a worked example with real numbers, and the three mistakes that make production bills run far above a prototype estimate. By the end you should be able to price a feature per user before shipping it, and you can [estimate your LLM API costs](https://www.xiake.icu/llm-api-cost-calculator.html) as you follow along.

## What You Are Actually Paying For: Tokens, Not Words

Providers bill by the **token**, not by the word or character. For English text, one token is roughly four characters or three quarters of a word, so a 750-word prompt lands near 1,000 tokens. That ratio is only an estimate — code, JSON, and non-English scripts can shift it by 10 to 20 percent — but it is close enough to turn a vague worry into a budget range.

One API call runs two meters at different rates:

- **Input tokens** are everything you send: the system prompt, tool definitions, retrieved documents, conversation history, and the user's latest message.
- **Output tokens** are everything the model generates, including the visible answer and any hidden reasoning or "thinking" tokens on reasoning models. Output is typically five to ten times more expensive per token than input because generating it is slower and more compute-intensive.

Most providers quote a standard input price, a discounted **cached input** price for repeated prompt prefixes, and an output price, all per million tokens. At a representative mid-tier rate of $1.25 per million input and $10.00 per million output, one cent buys about 8,000 input tokens — roughly 6,000 words of prompt — but only about 1,000 output tokens, a short page of prose.

Two more charges hide in the fine print. Many models apply a **long-context surcharge** once a single request crosses a threshold such as 128,000 tokens, sometimes doubling the input rate for the entire request. On reasoning models, internal chain of thought is billed as output even though the user never sees it: a concise 200-word answer can carry 1,500 invisible reasoning tokens on the invoice.

## The Formula for Cost Per Call and Cost Per Month

Once you separate fresh input, cached input, and output, the arithmetic is straightforward. Convert each token count to millions by dividing by 1,000,000, multiply by its own rate, and add the three parts:

> Cost per call = (fresh input ÷ 1,000,000 × input price) + (cached input ÷ 1,000,000 × cached price) + (output ÷ 1,000,000 × output price)

Then scale by traffic:

> Monthly cost = cost per call × calls per day × days per month

The two inputs people get wrong most often are the **cached share** and the **call count**. Cached input is the portion of your prompt prefix that matches an earlier request closely enough for the provider to reuse its internal state, often billed at around one tenth of the standard input rate. If caching is off or your prefix changes every call, set the cached share to zero.

The call count is not the number of user messages; it is the number of API requests your servers actually make. One user question can trigger a classification call, two tool calls, a main generation call, and a repair call after malformed JSON. At 1.2 API calls per user task, any estimate based on user tasks is 20 percent too low before token sizes are even considered.

## A Worked Example: 5,000 Calls a Day With 60% Cached Input

Take a realistic mid-sized app: **5,000 API calls per day**, **1,200 input tokens** and **400 output tokens** per call, at **$1.25 per million fresh input**, **$0.13 per million cached input**, and **$10.00 per million output**. Suppose 60 percent of the input is a stable cached prefix (720 tokens), leaving 480 fresh input tokens. Assume 30 days in the month.

Per call:

- Fresh input: `480 ÷ 1,000,000 × $1.25 = $0.0006`
- Cached input: `720 ÷ 1,000,000 × $0.13 = $0.0000936`
- Output: `400 ÷ 1,000,000 × $10.00 = $0.0040`
- **Total per call = $0.0046936**, about **half a cent**

Now multiply by 5,000 calls a day and 30 days:

| Line item | Tokens per day | Cost per day | Cost per month |
| --- | --- | --- | --- |
| Fresh input (480/call) | 2,400,000 | $3.000 | $90.00 |
| Cached input (720/call) | 3,600,000 | $0.468 | $14.04 |
| Output (400/call) | 2,000,000 | $20.000 | $600.00 |
| **Total** | **8,000,000** | **$23.468** | **$704.04** |

That is **$8,448.48 per year**. Without caching, all 1,200 input tokens are billed at $1.25 per million: `1,200 × 5,000 = 6,000,000` input tokens a day, or `6 × $1.25 = $7.50` a day. Added to the unchanged $20.00 of output, the uncached bill is **$27.50 a day, $825 a month, $9,900 a year** — so the 60 percent cache hit rate saves **$120.96 a month**.

Notice the asymmetry. Output is only 400 of the 1,600 tokens in each call (25 percent), yet it accounts for `$20.00 ÷ $23.468 = 85.2 percent` of the cached bill. Shortening the answer from 400 to 250 output tokens would remove `150 × 5,000 × 30 = 22,500,000` output tokens a month, saving `22.5 × $10 = $225` a month — nearly twice what caching saved. If your token figures came from pasted text rather than production logs, you can [estimate the token count of a sample prompt](https://www.xiake.icu/prompt-token-converter.html) before plugging it into the volume math.

## Three Mistakes That Inflate Real LLM Bills

**Mistake 1: Pricing the first message instead of the average conversation.** A demo starts with a short system prompt and one user line. Production chats resend the entire transcript on every turn. Imagine a 900-token system prompt plus 200 tokens of user text on turn one, then six turns of 250-token replies and 200-token follow-ups. Turn one sends about 1,100 input tokens; turn six sends roughly 4,500. The average across the conversation is near 3,000 tokens, almost three times what the demo measured. Even with 60 percent of the 900-token prefix cached, the extra 1,800 fresh tokens per call add `1,800 × 5,000 = 9,000,000` fresh input tokens a day, or `9 × $1.25 = $11.25` a day — **$337.50 a month** that never appeared in the prototype estimate. Measure average input tokens per API call from a week of real logs, and include retries in the call count.

**Mistake 2: Treating max_tokens as a cost control.** Setting `max_tokens = 400` puts a ceiling on a runaway answer; it does not lower the price of any token the model actually writes. You pay for output tokens generated, whether they are useful prose, a verbose JSON payload with long field names, or invisible reasoning steps. On a reasoning model that emits 1,200 hidden thinking tokens before a 300-token answer, the bill shows 1,500 output tokens: `1,500 ÷ 1,000,000 × $10 = $0.015` per call, or **$75 a day ($2,250 a month)** at 5,000 calls. The levers that work are explicit brevity instructions, compact JSON schemas with short keys, and routing simple tasks to smaller models — not a higher cap.

**Mistake 3: Assuming caching is automatic and that long context is linear.** Cache discounts require a stable prefix above a provider's minimum length (often around 1,000 tokens), and cached state expires after a period of inactivity. Putting a live timestamp or a user ID at the *start* of the system prompt changes the prefix on every call and silently drops your cache hit rate from 60 percent to zero, taking the example from $704.04 back to $825 a month. Move variable data to the end of the prompt, after the static instructions. Separately, crossing a long-context threshold is a cliff, not a slope: at a doubled $2.50-per-million input rate above 128K tokens, one 150,000-token document costs `150 × $2.50 = $0.375`, while 100 calls of 1,500 tokens carry the same 150,000 tokens for `150 × $1.25 = $0.1875`. Identical token volume, double the price.

## Turning Token Cost Into a Product Decision

A per-call number only matters when compared with revenue. Suppose the 5,000 daily calls come from **500 subscribers making 10 calls a day**, each paying $12 a month, or **$6,000 in monthly recurring revenue**. The $704.04 API bill is 11.7 percent of revenue; add 15 percent retry overhead and it becomes **$809.65, or 13.5 percent** — workable. Now let 100 power users average 60 calls a day. Volume jumps to 11,000 calls daily, so `11,000 × $0.0046936 × 30 = $1,548.89` a month. A flat subscription with no usage cap carries a very different margin.

Three habits keep that margin intact. Log `prompt_tokens`, `completion_tokens`, and `cached_tokens` from every response, then budget from the 90th-percentile user rather than the average. Route by difficulty: a small model at $0.25 per million input tokens can handle classification and simple extraction, reserving the expensive model for hard calls. Finally, turn a monthly budget into a call ceiling before launch. At $0.0046936 per call, $1,000 buys about **213,000 calls a month, or 7,100 a day** — a limit you can enforce with rate limits and alerts.

Costs also vary enormously by workload shape. At the same $1.25 / $10.00 rates with no caching, a document summarizer running 1,000 calls a day at 15,000 input and 800 output tokens spends **$802.50 a month**; a support bot carrying 4,000 input tokens of history across 5,000 daily calls spends **$1,200 a month**; a content generator producing 2,000 output tokens 10,000 times a day spends **$6,750 a month**. The generator is expensive not because its prompts are long but because output dominates the bill. If you want to work through related unit economics, the [xiake.icu homepage](https://www.xiake.icu/) groups pricing, margin, subscription, and ROI calculators in one place.

## Where This Estimate Stops

This formula covers text-only per-token pricing. It excludes image, audio, and video inputs, embeddings, fine-tuning, batch discounts for asynchronous work, and negotiated enterprise rates. Provider prices change often, so enter the current rate from the official pricing page. Treat the result as a planning estimate, not an invoice reconciliation.

## The Bottom Line

Calculating LLM API costs means separating fresh input, cached input, and output, pricing each per million tokens, and scaling by real API call volume including retries. The biggest surprises rarely come from a model's sticker price; they come from multi-turn history resent on every call, output tokens that cost five to ten times as much as input, and cache prefixes broken by early variable text. Measure from production logs, shorten what you generate, and keep the static prefix static.

Take your average input and output token counts and your daily call volume, then [try the LLM API cost calculator](https://www.xiake.icu/llm-api-cost-calculator.html) to see the monthly and yearly total before your next release — and before your next invoice does it for you.
