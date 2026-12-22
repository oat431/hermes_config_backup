"""Build templates/money-book.xlsx, the blank money book.

Only needed after changing this file. Needs openpyxl:
    python build_money_book.py [output.xlsx]

The result holds no personal figures. Never build it from a filled-in copy.
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.worksheet.datavalidation import DataValidation

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "templates" / "money-book.xlsx"

FONT = "Arial"
INPUT = PatternFill("solid", fgColor="FFF9DB")
HEAD = PatternFill("solid", fgColor="1F3A4D")
GOOD = PatternFill("solid", bgColor="CDEBD0")
WARN = PatternFill("solid", bgColor="FFE3B0")
BAD = PatternFill("solid", bgColor="F6C9C5")
THB, PCT, DATE, MONTH = '#,##0;(#,##0);-', '0.0%;-0.0%;-', "yyyy-mm-dd", "yyyy-mm"
LAST = 3004        # last expense row
MONTHS = 24
ITEMS = [  # item, group (50/30/20), category
    ("Housing", "Needs", "Fixed"), ("Utilities and phone", "Needs", "Fixed"),
    ("Insurance", "Needs", "Fixed"), ("Food", "Needs", "Variable"),
    ("Transport", "Needs", "Variable"), ("Health", "Needs", "Variable"),
    ("Family", "Needs", "Fixed"), ("Debt payment", "Needs", "Fixed"),
    ("Eating out", "Wants", "Discretionary"), ("Subscriptions", "Wants", "Discretionary"),
    ("Shopping", "Wants", "Discretionary"), ("Fun and trips", "Wants", "Discretionary"),
    ("Other", "Wants", "Discretionary"),
]
IT0, IT1 = 8, 8 + len(ITEMS) - 1

wb = Workbook()


def sheet(name, title, note, widths):
    ws = wb.create_sheet(name)
    ws["A1"] = title
    ws["A1"].font = Font(name=FONT, size=14, bold=True)
    ws["A2"] = note
    ws["A2"].font = Font(name=FONT, size=10, italic=True, color="555555")
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.sheet_view.showGridLines = False
    return ws


def head(ws, row, names):
    for c, n in enumerate(names, 1):
        cell = ws.cell(row, c, n)
        cell.font = Font(name=FONT, size=10, bold=True, color="FFFFFF")
        cell.fill = HEAD
        cell.alignment = Alignment(wrap_text=True, vertical="center")


def put(ws, ref, value=None, fmt=None, inp=False, bold=False):
    cell = ws[ref]
    cell.value = value
    cell.font = Font(name=FONT, size=10, bold=bold, color="0000FF" if inp else "000000")
    if inp:
        cell.fill = INPUT
    if fmt:
        cell.number_format = fmt
    return cell


def name(n, ref):
    wb.defined_names[n] = DefinedName(n, attr_text=ref)


# ---------------------------------------------------------------- Start
ws = sheet("Start", "Money book", "Private. Never put a filled-in copy in a public repository or a chat with others.", [30, 96])
rows = [
    ("Yellow cells", "You fill these in. Everything else calculates itself."),
    ("1. Profile", "Income, essential costs, the size of the safety fund. Five minutes, once."),
    ("2. Budget", "What you plan per item. Rename items here if you like; the lists follow."),
    ("3. Expenses", "One line per payment, on the day. This is the habit that matters."),
    ("4. Months", "Type the income of each month. The rest comes from Expenses."),
    ("5. Safety fund", "One line per deposit or withdrawal."),
    ("6. Debts", "If there are any. The most expensive one is marked."),
    ("7. Holdings", "Funds and other savings, updated once a month at most."),
    ("8. Year", "One line per year, and what you own minus what you owe."),
    ("Example of an expense", "2027-01-05  |  Food  |  Lunch at work  |  60"),
    ("Not in this file", "Account numbers, card numbers, passwords, seed phrases."),
    ("Order of things", "Track 60 days. Save one month of essential costs. Clear expensive debt. Fill the safety fund. Only then invest."),
]
for i, (a, b) in enumerate(rows, 4):
    put(ws, f"A{i}", a, bold=True)
    put(ws, f"B{i}", b).alignment = Alignment(wrap_text=True)
ws["A4"].fill = INPUT
put(ws, "A18", "Where you are now", bold=True)
put(ws, "B18", '=IF(DaysCovered<60,"Phase 1: track expenses. "&DaysCovered&" of 60 days",'
               'IF(FundTarget=0,"Fill in Profile: essential costs",'
               'IF(FundBalance<MIN(Essentials,FundTarget),"Phase 2: the first month of the safety fund. "&TEXT(FundBalance/FundTarget,"0%")&" of the full target",'
               'IF(DearDebt>0,"Phase 2: clear the expensive debt, then fill the safety fund",'
               'IF(FundBalance<FundTarget,"Phase 2: safety fund. "&TEXT(FundBalance/FundTarget,"0%")&" of the target","Phase 3: start investing, simply")))))', bold=True)

# ---------------------------------------------------------------- Profile
ws = sheet("Profile", "Profile", "The numbers everything else uses. Check them when income or rent changes.", [44, 18, 60])
head(ws, 4, ["What", "Value", "Note"])
prof = [
    ("First month in this book", None, MONTH, True, "First day of the month, for example 2027-01-01", "StartMonth"),
    ("Take-home income per month (THB)", None, THB, True, "After tax and social security", "Income"),
    ("Essential costs per month (THB)", None, THB, True, "What you must pay even without a job. Estimate first, correct after 60 days", "Essentials"),
    ("Safety fund: how many months", 3, "0", True, "3 to start; 6 with irregular income, probation or people who depend on you", "FundMonths"),
    ("Debt counts as expensive from (per year)", 0.10, PCT, True, "A rule of thumb, not a law. Change it if you disagree", "DearRate"),
    ("Target: needs", 0.5, PCT, True, "The 50/30/20 rule is a starting point. In Bangkok, rent often breaks it", "TNeeds"),
    ("Target: wants", 0.3, PCT, True, "", "TWants"),
    ("Target: saving", "=1-TNeeds-TWants", PCT, False, "What is left", "TSave"),
    ("Safety fund target (THB)", "=Essentials*FundMonths", THB, False, "", "FundTarget"),
    ("Average surplus of finished months (THB)", f'=IFERROR(AVERAGEIFS(Months!H5:H{4+MONTHS},Months!A5:A{4+MONTHS},"<"&DATE(YEAR(TODAY()),MONTH(TODAY()),1),Months!B5:B{4+MONTHS},">0"),0)', THB, False, "Real, from Months. Zero until one month with income is over", "Surplus"),
    ("Months until the safety fund is full", '=IF(FundTarget=0,"",IF(FundBalance>=FundTarget,0,IF(Surplus<=0,"no surplus yet",ROUNDUP((FundTarget-FundBalance)/Surplus,0))))', "0", False, "If the whole surplus goes there", None),
    ("Days covered by Expenses", f"=IF(COUNT(Expenses!A5:A{LAST})=0,0,MAX(Expenses!A5:A{LAST})-MIN(Expenses!A5:A{LAST})+1)", "0", False, "From the first to the last entry", "DaysCovered"),
]
for i, (a, v, f, inp, note, nm) in enumerate(prof, 5):
    put(ws, f"A{i}", a)
    put(ws, f"B{i}", v, f, inp).alignment = Alignment(horizontal="right")
    put(ws, f"C{i}", note).alignment = Alignment(wrap_text=True)
    if nm:
        name(nm, f"Profile!$B${i}")

# ---------------------------------------------------------------- Expenses
ws = sheet("Expenses", "Expenses", "Date, item, what, amount. The two columns on the right fill themselves.", [13, 24, 40, 14, 16, 16])
head(ws, 4, ["Date", "Item", "What", "Amount (THB)", "Category", "Running total"])
for r in range(5, LAST + 1):
    for col, fmt in (("A", DATE), ("B", None), ("C", None), ("D", THB)):
        put(ws, f"{col}{r}", None, fmt, True)
    put(ws, f"E{r}", f'=IF(B{r}="","",IFERROR(INDEX(Budget!$C${IT0}:$C${IT1},MATCH(B{r},Budget!$A${IT0}:$A${IT1},0)),"unknown item"))')
    put(ws, f"F{r}", f'=IF(D{r}="","",SUM(D$5:D{r}))', THB)
dv = DataValidation(type="list", formula1=f"=Budget!$A${IT0}:$A${IT1}", allow_blank=True, showErrorMessage=True,
                    errorTitle="Unknown item", error="Choose an item from the list, or add it in Budget first.")
ws.add_data_validation(dv)
dv.add(f"B5:B{LAST}")
dd = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True, showErrorMessage=True,
                    errorTitle="Not a date", error="Type a date such as 2027-01-05.")
ws.add_data_validation(dd)
dd.add(f"A5:A{LAST}")
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Budget
ws = sheet("Budget", "Budget", "Plan against reality for one month. Rename an item before you use it, not after.", [24, 12, 16, 16, 16, 16, 12])
put(ws, "A4", "Month to look at", bold=True)
put(ws, "B4", '=IF(StartMonth="","",MAX(StartMonth,DATE(YEAR(TODAY()),MONTH(TODAY()),1)))', MONTH, True)
put(ws, "C4", "This month by itself. Type another first day of a month to look back.")
name("LookMonth", "Budget!$B$4")
head(ws, 7, ["Item", "Group", "Category", "Plan (THB)", "Real (THB)", "Left (THB)", "Status"])
for i, (item, group, cat) in enumerate(ITEMS):
    r = IT0 + i
    put(ws, f"A{r}", item, None, True)
    put(ws, f"B{r}", group, None, True)
    put(ws, f"C{r}", cat, None, True)
    put(ws, f"D{r}", None, THB, True)
    put(ws, f"E{r}", f'=IF(LookMonth="",0,SUMIFS(Expenses!D$5:D${LAST},Expenses!B$5:B${LAST},A{r},Expenses!A$5:A${LAST},">="&LookMonth,Expenses!A$5:A${LAST},"<"&EDATE(LookMonth,1)))', THB)
    put(ws, f"F{r}", f"=D{r}-E{r}", THB)
    put(ws, f"G{r}", f'=IF(AND(D{r}="",E{r}=0),"",IF(F{r}>=0,"ok","over"))')
T = IT1 + 1
put(ws, f"A{T}", "Total", bold=True)
for col in "DEF":
    put(ws, f"{col}{T}", f"=SUM({col}{IT0}:{col}{IT1})", THB, bold=True)
for rng, vals in ((f"B{IT0}:B{IT1}", "Needs,Wants"), (f"C{IT0}:C{IT1}", "Fixed,Variable,Discretionary")):
    v = DataValidation(type="list", formula1=f'"{vals}"', allow_blank=False, showErrorMessage=True)
    ws.add_data_validation(v)
    v.add(rng)
G = T + 3
head(ws, G, ["Group", "Target", "Target (THB)", "Plan (THB)", "Real (THB)", "Real share", ""])
for i, (g, t) in enumerate((("Needs", "TNeeds"), ("Wants", "TWants"))):
    r = G + 1 + i
    put(ws, f"A{r}", g)
    put(ws, f"B{r}", f"={t}", PCT)
    put(ws, f"C{r}", f"=Income*B{r}", THB)
    put(ws, f"D{r}", f"=SUMIFS(D{IT0}:D{IT1},B{IT0}:B{IT1},A{r})", THB)
    put(ws, f"E{r}", f"=SUMIFS(E{IT0}:E{IT1},B{IT0}:B{IT1},A{r})", THB)
r = G + 3
put(ws, f"A{r}", "Left for saving")
put(ws, f"B{r}", "=TSave", PCT)
put(ws, f"C{r}", f"=Income*B{r}", THB)
put(ws, f"D{r}", f"=Income-D{T}", THB)
put(ws, f"E{r}", f"=Income-E{T}", THB)
for r in range(G + 1, G + 4):
    put(ws, f"F{r}", f'=IF(N(Income)=0,"",E{r}/Income)', PCT)
ws.conditional_formatting.add(f"G{IT0}:G{IT1}", FormulaRule(formula=[f'$G{IT0}="over"'], fill=BAD))
ws.freeze_panes = "A8"

# ---------------------------------------------------------------- Months
ws = sheet("Months", "Months", "Type the income that really arrived. The rest is counted from Expenses.", [12, 15, 14, 14, 15, 14, 14, 15, 12, 16])
head(ws, 4, ["Month", "Income (THB)", "Fixed", "Variable", "Discretionary", "Unknown item", "Spent", "Surplus", "Saved share", "Surplus so far"])
for i in range(MONTHS):
    r = 5 + i
    put(ws, f"A{r}", '=IF(StartMonth="","",DATE(YEAR(StartMonth),MONTH(StartMonth),1))' if i == 0 else f'=IF(A{r-1}="","",EDATE(A{r-1},1))', MONTH)
    put(ws, f"B{r}", None, THB, True)
    for col, cat in (("C", "Fixed"), ("D", "Variable"), ("E", "Discretionary"), ("F", "unknown item")):
        put(ws, f"{col}{r}", f'=IF($A{r}="",0,SUMIFS(Expenses!$D$5:$D${LAST},Expenses!$E$5:$E${LAST},"{cat}",Expenses!$A$5:$A${LAST},">="&$A{r},Expenses!$A$5:$A${LAST},"<"&EDATE($A{r},1)))', THB)
    put(ws, f"G{r}", f"=SUM(C{r}:F{r})", THB)
    put(ws, f"H{r}", f'=IF(B{r}="","",B{r}-G{r})', THB)
    put(ws, f"I{r}", f'=IF(N(B{r})=0,"",H{r}/B{r})', PCT)
    put(ws, f"J{r}", f'=IF(B{r}="","",SUM(H$5:H{r}))', THB)
ws.conditional_formatting.add(f"H5:H{4+MONTHS}", FormulaRule(formula=['AND(ISNUMBER($H5),$H5<0)'], fill=BAD))
put(ws, f"A{6+MONTHS}", "Not counted above:")
put(ws, f"C{6+MONTHS}", f'=SUM(Expenses!D5:D{LAST})-SUM(G5:G{4+MONTHS})', THB)
put(ws, f"D{6+MONTHS}", "Zero is right. Otherwise an expense has no date, no item, or lies outside these 24 months.")
ws.freeze_panes = "B5"

# ---------------------------------------------------------------- Safety fund
ws = sheet("Safety fund", "Safety fund", "Only for a lost job, illness or a repair that can't wait. Taken something out? Refill it before investing.", [13, 16, 16, 16, 12, 40])
head(ws, 4, ["Date", "In (THB)", "Out (THB)", "Balance", "Progress", "Note"])
for r in range(5, 125):
    put(ws, f"A{r}", None, DATE, True)
    put(ws, f"B{r}", None, THB, True)
    put(ws, f"C{r}", None, THB, True)
    put(ws, f"D{r}", f'=IF(AND(B{r}="",C{r}=""),"",SUM(B$5:B{r})-SUM(C$5:C{r}))', THB)
    put(ws, f"E{r}", f'=IF(OR(D{r}="",FundTarget=0),"",D{r}/FundTarget)', PCT)
    put(ws, f"F{r}", None, None, True)
ws["H4"] = "Balance now"
put(ws, "H4", "Balance now (THB)", bold=True)
put(ws, "I4", "=SUM(B5:B124)-SUM(C5:C124)", THB, bold=True)
ws.column_dimensions["H"].width, ws.column_dimensions["I"].width = 20, 16
name("FundBalance", "'Safety fund'!$I$4")
ws.conditional_formatting.add("E5:E124", FormulaRule(formula=['AND(ISNUMBER($E5),$E5>=1)'], fill=GOOD))
ws.conditional_formatting.add("E5:E124", FormulaRule(formula=['AND(ISNUMBER($E5),$E5>=0.5,$E5<1)'], fill=WARN))
ws.freeze_panes = "A5"

# ---------------------------------------------------------------- Debts
ws = sheet("Debts", "Debts", "Rate per year as in the contract. Pay the minimum everywhere, and everything extra into the one marked 'first'.", [30, 16, 14, 18, 20, 12])
head(ws, 4, ["Debt", "Still owed (THB)", "Rate per year", "Minimum per month", "Interest this month", "Order"])
for r in range(5, 17):
    put(ws, f"A{r}", None, None, True)
    put(ws, f"B{r}", None, THB, True)
    put(ws, f"C{r}", None, PCT, True)
    put(ws, f"D{r}", None, THB, True)
    put(ws, f"E{r}", f'=IF(N(B{r})=0,"",B{r}*C{r}/12)', THB)
    put(ws, f"F{r}", f'=IF(N(B{r})=0,"",IF(COUNTIFS(B$5:B$16,">0",C$5:C$16,">"&N(C{r}))=0,"first",COUNTIFS(B$5:B$16,">0",C$5:C$16,">"&N(C{r}))+1))')
put(ws, "A17", "Total", bold=True)
for col in "BDE":
    put(ws, f"{col}17", f"=SUM({col}5:{col}16)", THB, bold=True)
put(ws, "A19", "Expensive debt (THB)")
put(ws, "B19", '=SUMIFS(B5:B16,C5:C16,">="&DearRate)', THB)
name("DearDebt", "Debts!$B$19")

# ---------------------------------------------------------------- Holdings
ws = sheet("Holdings", "Holdings", "Not needed before phase 3. A picture of what is there, not advice what to buy.", [30, 14, 18, 18, 14, 14, 44])
head(ws, 4, ["Holding", "Plan share", "Paid in (THB)", "Worth now (THB)", "Real share", "Gain", "Note (for tax funds: may be sold from which date)"])
for r in range(5, 17):
    put(ws, f"A{r}", None, None, True)
    put(ws, f"B{r}", None, PCT, True)
    put(ws, f"C{r}", None, THB, True)
    put(ws, f"D{r}", None, THB, True)
    put(ws, f"E{r}", f'=IF(OR(N(D{r})=0,D$17=0),"",D{r}/D$17)', PCT)
    put(ws, f"F{r}", f'=IF(N(C{r})=0,"",(D{r}-C{r})/C{r})', PCT)
    put(ws, f"G{r}", None, None, True)
put(ws, "A17", "Total", bold=True)
put(ws, "B17", "=SUM(B5:B16)", PCT, bold=True)
put(ws, "C17", "=SUM(C5:C16)", THB, bold=True)
put(ws, "D17", "=SUM(D5:D16)", THB, bold=True)
put(ws, "F17", '=IF(C17=0,"",(D17-C17)/C17)', PCT, bold=True)
put(ws, "A18", '=IF(OR(B17=0,ABS(B17-1)<0.0001),"","The plan shares add up to "&TEXT(B17,"0%")&", not 100%")')

# ---------------------------------------------------------------- Year
ws = sheet("Year", "Year", "Copy the three yellow figures once a year, on the last day.", [10, 16, 16, 16, 14, 18, 18, 18, 18])
head(ws, 4, ["Year", "Income", "Spent", "Saved", "Saved share", "Safety fund, 31 Dec", "Holdings, 31 Dec", "Debts, 31 Dec", "Owned minus owed"])
for i in range(3):
    r = 5 + i
    put(ws, f"A{r}", '=IF(StartMonth="","",YEAR(StartMonth))' if i == 0 else f'=IF(A{r-1}="","",A{r-1}+1)', "0")
    for col, src in (("B", "B"), ("C", "G")):
        put(ws, f"{col}{r}", f'=IF($A{r}="",0,SUMIFS(Months!{src}$5:{src}${4+MONTHS},Months!$A$5:$A${4+MONTHS},">="&DATE($A{r},1,1),Months!$A$5:$A${4+MONTHS},"<"&DATE($A{r}+1,1,1),Months!$B$5:$B${4+MONTHS},">0"))', THB)
    put(ws, f"D{r}", f"=B{r}-C{r}", THB)
    put(ws, f"E{r}", f'=IF(B{r}=0,"",D{r}/B{r})', PCT)
    for col in "FGH":
        put(ws, f"{col}{r}", None, THB, True)
    put(ws, f"I{r}", f'=IF(COUNT(F{r}:H{r})=0,"",N(F{r})+N(G{r})-N(H{r}))', THB)
put(ws, "A9", "Today:")
put(ws, "F9", "=FundBalance", THB)
put(ws, "G9", "=Holdings!D17", THB)
put(ws, "H9", "=Debts!B17", THB)
put(ws, "I9", "=F9+G9-H9", THB, bold=True)
put(ws, "A11", "Only months with an income count, so a year isn't distorted by months you haven't filled in yet.")

del wb["Sheet"]
for ws in wb:
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
wb.properties.creator = "Panomete"
wb.properties.title = "Money book (blank)"
wb.calculation.fullCalcOnLoad = True
OUT.parent.mkdir(parents=True, exist_ok=True)
wb.save(OUT)
print("written", OUT)
