# How Do You Calculate ROAS and Tell Whether Your Ads Actually Make Money?

On Monday morning the dashboard looks like a victory: Meta reports a 4.2x return on ad spend, Google Ads shows 3.8x, and someone posts a screenshot in the team channel. By month end, the bank balance tells a different story — $18,000 went out to ad platforms, and little came back as profit. Nobody made a math error. They measured the wrong thing.

Return on ad spend, or ROAS, is one of the most quoted numbers in digital marketing and one of the most misread. It counts revenue, not profit, so a campaign can post an impressive multiple while losing money on every order. Once you calculate ROAS properly and compare it against the break-even ROAS implied by your margins, the dashboard becomes a decision tool instead of a source of false confidence.

This guide walks through the formula step by step, works a full example with real numbers, and explains the three mistakes that quietly inflate reported ROAS. By the end you should be able to set a target ROAS that reflects your actual costs. You can [run your own numbers through the ROAS calculator](https://www.xiake.icu/roas-calculator.html) as you follow along.

## What ROAS Measures — and What It Leaves Out

ROAS answers one narrow question: how much attributed revenue came back for each dollar of media spend?

> ROAS = Revenue attributed to ads ÷ Ad spend

Spend $5,000 on a campaign that generates $20,000 in attributed sales and the result is 4.0, usually written as **4x**, **4:1**, or **400%**. Those three notations describe the same number; pick one convention and stick to it. Mixing them in a sentence — "a target of 3.0, or 300% more" — is a small error that causes real confusion in budget meetings.

The critical limitation is in the numerator. Revenue is the gross value of orders before product costs, shipping, payment processing, returns, and overhead. ROI, by contrast, is based on profit: `(Net profit ÷ Total cost) × 100`. A 4x ROAS does not mean a 300% return on investment, or even a 400% one. If your products carry a 25% gross margin, that 4x campaign converts $4 of revenue into $1 of gross profit, which exactly equals the $1 spent on ads. You worked hard all month to break even.

That is why ROAS is useful for comparing the efficiency of one campaign against another, but useless on its own as a verdict on profitability. It needs a companion number.

## How to Calculate ROAS in Four Steps

The arithmetic is a single division. Getting the inputs right is where the work lies.

**1. Fix the period and the scope.** Whether you are evaluating one campaign over a week or all paid channels over a quarter, use the exact same date range for spend and revenue. Platforms attribute conversions to the click date while refunds settle days later, so leave a short lag before finalizing a period. Comparing a full month of spend against three weeks of sales makes ROAS look artificially low.

**2. Total the ad spend.** For a platform-level figure, use the media cost the platform charged you. For a business-level figure, add agency retainers, freelance creative, tracking software, and invoice taxes or currency fees. Label which version you used; platform ROAS and all-in ROAS are not comparable numbers.

**3. Total the attributed revenue.** Include only sales reasonably credited to the ads in scope, not total store revenue, and deduct cancellations and refunds where the data allows. This is the softest input because it depends on your tracking setup and attribution model.

**4. Divide and express consistently.** Revenue ÷ spend gives the multiple. Multiply by 100 if your team prefers percentages. Never compare a 7-day-click ROAS from one platform with a 28-day view-through ROAS from another and call it a like-for-like result.

If you want a broader set of related metrics in one place, the [xiake.icu homepage](https://www.xiake.icu/) collects calculators for margins, break-even analysis, CAC, and ROI alongside the ROAS tool.

## Break-Even ROAS: The Only Benchmark That Matters for Your Business

Ask "what is a good ROAS?" and you will hear answers like 3x or 4x. Those numbers are meaningless without your cost structure. A 2x ROAS is excellent on a 70% margin digital product and catastrophic on a 20% margin physical one.

The useful benchmark is your **break-even ROAS**: the minimum multiple at which gross profit on ad-driven revenue just covers the ad spend.

> Break-even ROAS = 1 ÷ Gross margin

The derivation is short. If your gross margin is `m`, each $1 of revenue leaves $m of gross profit to pay for ads. You break even when `Revenue × m = Ad spend`, which rearranges to `Revenue ÷ Ad spend = 1 ÷ m`.

Here, "gross margin" means contribution margin before ad spend: revenue minus product cost, packaging, outbound shipping, payment fees, and an allowance for returns. It is not the catalogue markup and not net profit margin. The relationship is unforgiving:

| Gross margin | Break-even ROAS | Revenue needed per $1,000 of ad spend |
| --- | --- | --- |
| 20% | 5.00x | $5,000 |
| 30% | 3.33x | $3,333 |
| 37% | 2.70x | $2,700 |
| 50% | 2.00x | $2,000 |
| 65% | 1.54x | $1,538 |

Every point of margin you lose raises the bar your ads have to clear. If you are unsure of your margin, [calculate your gross margin](https://www.xiake.icu/profit-margin-calculator.html) from last month's settled numbers rather than a product price sheet — the difference between margin and markup alone can shift the break-even point by a full turn.

## A Worked Example With Real Numbers

Suppose an online store spends **$6,000** on a Meta campaign over 30 days and attributes **$24,000** in sales to it.

`ROAS = $24,000 ÷ $6,000 = 4.0x (400%)`

At first glance that looks healthy. Now add the unit economics. The product sells for **$80**. Each order costs **$42** to manufacture or buy, **$6** for packaging and shipping, and **$2.40** in payment processing fees (3% of $80).

- Total variable cost per order = $42 + $6 + $2.40 = **$50.40**
- Contribution gross profit per order = $80 − $50.40 = **$29.60**
- Gross margin = $29.60 ÷ $80 = **37%**
- Break-even ROAS = 1 ÷ 0.37 = **2.70x**

The campaign cleared 2.70x, so it made money. Here is the full monthly picture:

- Orders = $24,000 ÷ $80 = **300 orders**
- Total gross profit = 300 × $29.60 = **$8,880** (equivalently $24,000 × 0.37)
- Gross profit after ad spend = $8,880 − $6,000 = **$2,880**
- Return on the ad budget = $2,880 ÷ $6,000 = **48%**

Now change one assumption. Imagine the same product actually carries a 20% contribution margin after freight and returns. Break-even ROAS becomes `1 ÷ 0.20 = 5.0x`. The exact same 4.0x campaign produces `$24,000 × 0.20 − $6,000 = $4,800 − $6,000 = −$1,200`. The dashboard still says 400%, and the business lost $1,200. This single comparison explains more campaign disagreements than almost any other calculation in marketing.

## Three Mistakes That Make ROAS Look Better Than It Is

**Mistake 1: Using markup instead of margin in the break-even formula.** Margin is profit divided by *revenue*; markup is profit divided by *cost*. A product costing $50 and selling for $80 has a $30 profit, which is a 37.5% margin but a 60% markup. Plug 60% into `1 ÷ margin` and you get a break-even ROAS of 1.67x, when the real figure is 2.67x. You would happily scale a campaign that is actually below break-even. Always express the denominator as a share of the selling price.

**Mistake 2: Shrinking the denominator to media cost only.** Suppose the $6,000 campaign above also required a $900 agency fee and $300 in creative and tracking tools. All-in spend is $7,200, so ROAS falls from `$24,000 ÷ $6,000 = 4.0x` to `$24,000 ÷ $7,200 = 3.33x`. With a 37% margin, gross profit is still $8,880, and profit after all acquisition costs is $8,880 − $7,200 = $1,680 rather than $2,880. Excluding 17% of your costs from the denominator inflates ROAS by roughly the same proportion, and the omission is invisible on the ad platform's own report.

**Mistake 3: Adding platform-reported revenue together.** A shopper sees a Meta ad, leaves, searches your brand on Google a week later, and buys a $120 order. Meta, using a 7-day click window, claims the $120. Google, using last-click attribution, claims the same $120. Summing the two dashboards reports $240 of revenue from one real sale and makes blended performance look twice as strong as it is. Platform ROAS is fine for relative comparisons *inside* one platform; it is not a measure of total business return. For that, use blended ROAS (often called MER): total store revenue ÷ total marketing spend, with no attribution model involved.

## Platform ROAS, Attribution Windows, and Why Numbers Disagree

Even with perfect arithmetic, two platforms report different ROAS for the same month because they use different attribution rules. Last-click gives all credit to the final touchpoint, flattering branded search and understating awareness channels; first-click does the reverse. Data-driven and linear models spread credit across touchpoints but need enough conversion volume to work reliably.

Windows matter just as much. A 1-day-view conversion is not the same event as a 30-day-click conversion, and longer windows mechanically raise reported ROAS. Before acting on a comparison, check the attribution model, the lookback window, and whether view-through conversions are included.

Platforms also format the number differently. Google Ads expresses target ROAS as a percentage (400%), Meta as a decimal goal (4.000), and Amazon Ads reports ACOS alongside ROAS — ACOS is simply the inverse, so 4x ROAS equals 25% ACOS. A target that looks like a typo in one interface is often the same instruction written another way.

## Turning Break-Even Into a Target ROAS

Break-even is a survival line, not a goal. To set an actual target, decide what profit you want from each dollar of ad spend and add it to the break-even calculation:

> Target ROAS = (1 + desired return on ad spend) ÷ contribution margin

With a 37% margin and a desired 25% return on the ad budget, that is `1.25 ÷ 0.37 = 3.38x`. At a 4.0x actual ROAS you beat the target; at 3.0x you are still profitable but under-earning relative to the goal.

New-customer acquisition adds one more consideration. If a first order barely clears break-even but 30% of buyers reorder within six months, the lifetime contribution can justify bidding above first-order break-even — provided you track cohorts and know your repeat rate. Treat that as a measured exception, not an excuse to ignore margin. Recalculate your contribution margin whenever supplier costs, shipping rates, or return rates move, because a quiet two-point margin drop can turn a comfortable 3.2x campaign into a losing one.

## The Bottom Line

ROAS is a ratio of attributed revenue to ad spend, and it is only as trustworthy as the spend, revenue, and margin figures behind it. Compute it on a consistent period, compare it against `1 ÷ contribution margin`, and check all-in costs and attribution overlaps before scaling a campaign. A 4x ROAS is a great result on a 37% margin and a loss on a 20% one — the number never tells you which without the rest of the math.

Take your last 30 days of ad spend and attributed revenue and [try the ROAS calculator](https://www.xiake.icu/roas-calculator.html) with your real gross margin. Five minutes with accurate inputs will tell you more than another week of arguing about whether 4x is "good."
