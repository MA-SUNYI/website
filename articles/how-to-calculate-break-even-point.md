# How Do You Calculate the Break-Even Point for a Small Business?

A coffee roastery owner I know used to check one number every Monday: last month's revenue. It was $14,200, up 18% from the month before, and the growth felt like proof the business was working. Then the bank balance dropped. Rent had gone up, a part-time barista had been hired, and shipping costs for online orders had crept higher. Revenue was climbing while the business was quietly losing money on every bag sold. Nobody had ever calculated the sales level where the operation stopped losing money.

That level is the **break-even point**, and it is the single most useful number for answering questions that revenue alone cannot: how many orders do we need before a new hire pays for itself, is a 10% price cut affordable, and how bad can a slow month get before we are underwater? It is not complicated arithmetic, but it does require sorting your costs honestly and resisting a few tempting shortcuts.

This guide walks through the formulas, works one complete example with real numbers, and examines the three errors that make break-even calculations unreliable. By the end you will be able to turn a target profit into a concrete sales goal. You can [calculate your break-even point](https://www.xiake.icu/break-even-calculator.html) alongside the example to see how each input moves the result.

## What the Break-Even Point Actually Tells You

Break-even is the sales level at which total revenue equals total cost, so operating profit is exactly zero. Sell one unit less and you lose money; sell one unit more and that unit's contribution drops straight into profit.

The idea is easy to state and surprisingly easy to misuse, because "cost" is not one bucket. To build a usable model you need to classify every expense by how it behaves when sales volume changes:

- **Fixed costs** stay essentially flat over the period you are measuring, whether you sell zero units or a thousand: rent, insurance, accounting, salaried staff, software subscriptions, loan interest.
- **Variable costs** rise with every additional sale: raw materials, packaging, outbound shipping, payment processing fees, marketplace commissions, sales commission, and hourly labor tied directly to production.
- **Semi-variable costs** contain both pieces. A delivery van has a fixed lease payment plus fuel and maintenance that scale with miles driven. A phone bill has a base charge plus overage. Split these rather than forcing them into one category.

The period matters as much as the classification: monthly fixed costs produce a monthly break-even point, annual costs an annual one. Mixing an annual insurance premium with monthly rent produces a number that looks precise and means nothing. Break-even is also a **profit** threshold, not a cash threshold — a business can break even on paper and still run out of cash if customers pay in 60 days while suppliers want payment upfront.

## The Two Formulas You Need

Everything rests on one intermediate figure: **contribution margin per unit**, the money left from a sale after the variable cost of delivering that sale.

> Contribution margin per unit = Selling price − Variable cost per unit

It is the amount each sale contributes toward paying fixed costs; once those are covered, every extra unit adds that same amount to profit. You can express break-even in two ways: use units for discrete products or subscriptions, and revenue for services, mixed items, or a dollar sales target.

> Break-even point (units) = Fixed costs ÷ Contribution margin per unit

> Break-even point (revenue) = Fixed costs ÷ Contribution margin ratio

The contribution margin ratio is simply `Contribution margin per unit ÷ Selling price`, written as a decimal or percentage. The two formulas are algebraically identical: break-even revenue is just break-even units multiplied by the selling price.

Two extensions turn the threshold into an actual planning tool:

> Units for a target profit = (Fixed costs + Target profit) ÷ Contribution margin per unit

> Margin of safety = (Expected sales − Break-even sales) ÷ Expected sales × 100

Margin of safety tells you how far sales can fall before a loss. Breaking even at 240 units against a 300-unit forecast gives a 20% cushion; at 285 units it is only 5% — very different risk for the same forecast.

Before trusting the ratio, make sure you are not confusing margin with markup: margin is a share of the *selling price*, markup a share of *cost*. If unsure, [calculate your profit margin](https://www.xiake.icu/profit-margin-calculator.html) from settled revenue and cost of goods sold rather than a price list.

## A Worked Example With Real Numbers

Consider a small online business selling specialty coffee beans in 12-ounce bags at **$32 each**. Here is the cost structure for one bag:

| Item | Per bag | Type |
| --- | --- | --- |
| Green coffee and roasting loss | $7.00 | Variable |
| Bag, label, and shipping box | $2.00 | Variable |
| Postage | $1.50 | Variable |
| Payment processing (3% of $32) | $0.96 | Variable |
| **Total variable cost** | **$11.46** | — |
| Workshop rent | $1,500 | Fixed / month |
| Salaries and payroll taxes | $2,400 | Fixed / month |
| Software, accounting, insurance | $600 | Fixed / month |
| **Total fixed cost** | **$4,500** | **Fixed / month** |

For clean arithmetic, let us carry the variable cost as **$12.00 per bag** (rounding up the $0.54 difference covers a small allowance for damaged or returned bags). Now run the formulas:

1. Contribution margin per bag = $32 − $12 = **$20**
2. Contribution margin ratio = $20 ÷ $32 = **0.625 (62.5%)**
3. Break-even units = $4,500 ÷ $20 = **225 bags per month**
4. Break-even revenue = $4,500 ÷ 0.625 = **$7,200 per month** (check: 225 × $32 = $7,200)

At 225 bags, revenue is $7,200, variable cost is 225 × $12 = $2,700, and fixed cost is $4,500, so profit is zero. Bag 226 adds $32 of revenue and $12 of variable cost, lifting profit by exactly $20.

Now add a goal of **$2,000 per month** before tax:

`Units = ($4,500 + $2,000) ÷ $20 = 325 bags`, or `$10,400` in revenue.

If the realistic forecast is 300 bags a month, the margin of safety is `(300 − 225) ÷ 300 = 25%`, and profit is `(300 × $20) − $4,500 = $1,500`. Sales would have to fall by 75 bags before the business lost money.

The interesting part is what happens when one input changes. A $2 increase in postage or a marketplace commission cuts contribution to $18, pushing break-even up to `$4,500 ÷ $18 = 250 bags` — 25 extra bags every month just to stand still. Raising the price from $32 to $36 instead lifts contribution to $24 and drops break-even to `$4,500 ÷ $24 = 187.5`, or **188 bags**, a 16% reduction in required volume. And hiring a $1,200/month packaging assistant raises fixed costs to $5,700, requiring `$5,700 ÷ $20 = 285 bags` — 60 more bags every month, permanently. Running that division *before* signing the offer letter is the highest-value use of the whole calculation.

## Three Mistakes That Quietly Wreck the Calculation

**Mistake 1: Confusing margin with markup.** Suppose a bag costs $12 to make and sells for $32. The $20 difference is a **62.5% margin** ($20 ÷ $32) but a **166.7% markup** ($20 ÷ $12). If you plug the markup into the revenue formula, break-even becomes `$4,500 ÷ 1.667 = $2,700` instead of $7,200. You would believe the business covers its rent at roughly 85 bags a month when it actually needs 225. Contribution margin must always be divided by the selling price, never by cost.

**Mistake 2: Leaving variable costs out of the per-unit figure.** The $12 above includes postage and a 3% payment fee, two items owners routinely treat as "overhead" and file with fixed costs. Do that and contribution looks like $23 instead of $20, so break-even appears to be `$4,500 ÷ $23 = 196 bags` rather than 225. Add the missing $3 back as a fixed cost and the same error reappears as a higher monthly rent; either way you are off by almost 30 bags. Go through a real month of bank and card statements and ask of each expense, "would this still exist if I sold one fewer bag?" If the answer is no, it belongs in variable cost. Owner's draw and loan *principal* repayments, by contrast, are not operating expenses at all and should not be in either bucket.

**Mistake 3: Treating accounting break-even as cash break-even.** At 225 bags the income statement shows zero profit, but cash timing can still hurt. If a wholesale account takes 45 days to pay while coffee is purchased upfront, a growth month can still drain cash. Likewise, a $4,000 machine bought outright is a cash outflow now but a capital expense spread over years in the accounts — dropping its full price into one month's fixed costs spikes break-even for a single month. Track a 13-week cash forecast alongside the break-even number.

## Applying Break-Even to Services and Multi-Product Businesses

Service businesses do not sell bags; they sell hours, projects, or retainers. The formula is unchanged if you define the unit sensibly. A design consultancy with $6,000 in monthly fixed costs, a $120 hourly billing rate, and $20 of variable cost per billable hour (freelance help, software, subcontracted printing) has a $100 contribution margin, so it must bill **60 hours a month** to break even. If the team is only billable 65% of working hours, that is roughly 23 hours of payroll per week spent on revenue-generating work — a useful reality check before hiring another designer.

For multi-product businesses, work in revenue terms with the weighted contribution margin ratio instead of hunting for a single "unit." Suppose 70% of revenue comes from a product line with a 60% contribution margin ratio and 30% from one with a 25% ratio. The blended ratio is `(0.70 × 0.60) + (0.30 × 0.25) = 0.495`, or 49.5%. Against $9,000 of monthly fixed costs, break-even revenue is `$9,000 ÷ 0.495 = $18,182`. The moment the lower-margin line grows to 50% of revenue, the blended ratio falls to 42.5% and break-even revenue jumps to `$21,176` — nearly $3,000 more sales for the same cost base.

You can also invert the model to stress-test pricing. Solve for the minimum price at a given volume with `Price = (Fixed costs ÷ units) + Variable cost per unit`. At 200 bags and $4,500 fixed costs, that is `$22.50 + $12 = $34.50`: any discount below $34.50 at that volume loses money, even though $34.50 is well above the $12 variable cost. The full collection of calculators on the [xiake.icu homepage](https://www.xiake.icu/) covers adjacent decisions like margin, ROI, and pricing so you can check the whole picture before committing.

## The Bottom Line

The break-even point is not a prediction of what you will sell; it is the bar your sales must clear to justify the costs you have already committed to. Separate fixed from variable costs for one consistent period, compute contribution margin against the selling price, and divide fixed costs by that contribution to get units or revenue. Then use the number in reverse: before taking on a hire, a lease, or a discount, divide the new fixed commitment by your contribution margin to see exactly how many extra sales it demands, and check your margin of safety to see how much room you have to absorb a bad month.

Take last month's real price, variable costs, and fixed costs and [try the break-even calculator](https://www.xiake.icu/break-even-calculator.html) with your own numbers. Five minutes with honest inputs will tell you more about your pricing and growth plans than another quarter of guessing from the revenue dashboard.
