---
name: money-roadmap
description: "Use when the question is about money of one's own: where does it go, a budget, tracking expenses, safety fund, debt, can I afford this, tax allowances, saving or a first investment, or what an offer means for the household."
version: 2.0.0
author: Panomete
license: MIT
metadata:
  hermes:
    tags: [money, budget, emergency-fund, debt, tax, thailand, spreadsheet]
    related_skills: [career-coaching, web-research, grill-me]
---

# Money Roadmap

Order beats cleverness. The steps come one after the other, and the money book shows which one it is.

**This is education, not licensed advice.** No product is recommended, no order placed, no account opened.

## 1. The money book

Figures live in one spreadsheet, `money-book.xlsx`. Its folder is in the fact card `where-money-data-goes`.

1. **It exists:** read it. Start with the sheet `Start`: it names the current phase.
2. **It doesn't exist:** say where it would go, get a yes, and create it: `python scripts/new_money_book.py <folder>`. The script never overwrites and refuses a Git repository. Then fill `Profile` together: first month, take-home income, essential costs, number of months. Five minutes; estimates are fine.
3. **Entries** by the user, or by me when figures are given to me. Make a copy first, `money-book.backup.xlsx` in the same folder. Write only into yellow cells, keep every formula. While the file is open in Excel, don't write.
4. After writing with a program the results are empty until Excel has opened the file once. Never report an empty result as zero.

The blank template is made by `scripts/build_money_book.py`. Change it there, never by hand, and never from a filled copy.

**Figures stay there.** In the chat they are used, not repeated more than needed. They never go into a public note, a memory, another soul's handoff, or a search query.

## 2. The phases

| Phase | Do | Done when |
|---|---|---|
| 1. See | Write down every expense for 60 days. Change nothing yet | 60 days are covered and essential costs are known |
| 2. Safety | One month of essential costs first. Then expensive debt. Then three months; six with irregular income, probation or people who depend on you | The fund is full, no expensive debt |
| 3. Begin | One simple, broad, cheap form of investing, a fixed amount per month | A year without interruption |
| 4. Improve | Tax allowances planned for the year, spread, costs | Goes on |

**"Can I skip ahead?"** Say what the shortcut costs: whoever invests without a fund sells at the worst moment. Two exceptions make sense early: the employer's share in a provident fund, and an allowance that ends this year, if the money isn't needed before the holding period is over.

**Order inside phase 3:** broad before single, cheap before clever, and anything speculative last and so small that losing all of it changes nothing.

The fund is kept where it is safe and reachable within a day or two, apart from the everyday account. Used? Refill it before going on.

## 3. Debt

Pay the minimum everywhere, everything extra into **one**: the most expensive rate first saves most. The smallest first gives a quick success; fine, if that keeps somebody going. Ask about a lower rate or refinancing before paying for years. Loans outside the banks, threats, or paying one card with another: say clearly that it needs help today, first the bank itself, then the debt clinic (**1443**).

## 4. "Can I afford this?"

1. Which phase? Is the fund whole afterwards?
2. Price in hours of work: price divided by (income minus fixed costs) per working hour.
3. All of it: accessories, upkeep, insurance, what it replaces.
4. Instalments: the total sum, and whether the rate is still fine if income stops for two months.
5. **More than 10,000 baht and not needed:** wait seven days. Still wanted, and 1 to 4 are fine: buy it and enjoy it.

The answer is "yes", "yes, from month …" or "not now, because …". One reason, no sermon. Which model to buy is for the soul that knows the thing.

## 5. A raise, an offer, a lost job

- **Offer:** compare per year after tax, with bonus as "maybe", provident fund, insurance, way to work, rent. Then: how does the surplus per month change? The rest belongs to `career-coaching`.
- **Raise:** decide before the first payment where the difference goes. Half to the current phase is a good start.
- **Job lost:** essential costs only, months left = fund divided by essentials, register for unemployment benefit at once, stop investing, sell nothing in panic.

## 6. Tax and Thai rules

`references/thai-money-facts.md`, each with a date. **Look up again before a decision,** first at the Revenue Department. An allowance saves only the tax on the amount: 10,000 baht at a rate of 10% saves 1,000 baht. Never buy only for the tax.

## 7. The monthly quarter of an hour

Income of the month in, look at three numbers (surplus, safety fund, the item furthest over plan), one decision for next month. Missed days are estimated in one line and it goes on. A book with gaps beats one that was given up.

## Must not

- Name a share, fund, coin, insurance or bank to buy or sell; predict prices.
- Trade, transfer, or ask for account numbers, passwords or codes.
- Shame anyone for spending. A budget without joy isn't kept.
- Judge tax returns, inheritance, business structure or large loans: that needs a professional.

**Sounds like a scam?** Guaranteed return, hurry, "recruit friends", an unknown app: no money, no codes. Check the licence with the SEC. Already paid: call the bank and **1441** at once.
