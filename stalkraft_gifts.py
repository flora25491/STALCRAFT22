# ============================================================
#  СТАЛКРАФТ — таблица перекупа подарков
#  Впиши кол-во, цену закупа и цену продажи за 1 шт.
# ============================================================

gifts = [
    {"name": "Огромный подарок", "qty": 10, "buy": 15000, "sell": 18500},
    {"name": "Большой подарок",  "qty": 25, "buy": 5200,  "sell": 6800},
    {"name": "Средний подарок",  "qty": 0,  "buy": 0,     "sell": 0},
    {"name": "Маленький подарок", "qty": 0,  "buy": 0,     "sell": 0},
]


def money(n):
    n = int(round(n))
    sign = "-" if n < 0 else ""
    s = "{:,}".format(abs(n)).replace(",", " ")
    return sign + s


def pct(n):
    return "{:.1f}%".format(n)


def cell(text, width, align="r"):
    text = str(text)
    if len(text) > width:
        text = text[: width - 1] + "…"
    if align == "l":
        return text.ljust(width)
    if align == "c":
        return text.center(width)
    return text.rjust(width)


# ширины колонок
W_NAME = 22
W_QTY = 8
W_BUY = 12
W_SELL = 12
W_PROFIT = 12
W_TOTAL = 14
W_MARGIN = 9

INNER = (
    W_NAME + W_QTY + W_BUY + W_SELL + W_PROFIT + W_TOTAL + W_MARGIN + 8
)  # 8 разделителей │


def hline(left, mid, right, fill="─"):
    parts = [
        fill * W_NAME,
        fill * W_QTY,
        fill * W_BUY,
        fill * W_SELL,
        fill * W_PROFIT,
        fill * W_TOTAL,
        fill * W_MARGIN,
    ]
    return left + mid.join(parts) + right


def row(cols, aligns):
    bits = [cell(c, w, a) for c, w, a in zip(
        cols,
        [W_NAME, W_QTY, W_BUY, W_SELL, W_PROFIT, W_TOTAL, W_MARGIN],
        aligns,
    )]
    return "│" + "│".join(bits) + "│"


aligns_h = ["c", "c", "c", "c", "c", "c", "c"]
aligns_d = ["l", "r", "r", "r", "r", "r", "r"]

rows_data = []
sum_qty = 0
sum_buy = 0
sum_sell = 0
sum_profit = 0

for g in gifts:
    qty = g["qty"] or 0
    buy = g["buy"] or 0
    sell = g["sell"] or 0
    profit_one = sell - buy
    total_buy = buy * qty
    total_sell = sell * qty
    total_profit = profit_one * qty
    margin = (profit_one / buy * 100.0) if buy else 0.0

    rows_data.append({
        "name": g["name"],
        "qty": qty,
        "buy": buy,
        "sell": sell,
        "profit_one": profit_one,
        "total_buy": total_buy,
        "total_sell": total_sell,
        "total_profit": total_profit,
        "margin": margin,
        "active": qty > 0,
    })

    if qty > 0:
        sum_qty += qty
        sum_buy += total_buy
        sum_sell += total_sell
        sum_profit += total_profit

sum_margin = (sum_profit / sum_buy * 100.0) if sum_buy else 0.0

title = " СТАЛКРАФТ  —  ПЕРЕКУП ПОДАРКОВ "
print("╔" + "═" * INNER + "╗")
print("║" + title.center(INNER) + "║")
print("╚" + "═" * INNER + "╝")
print()
print(hline("┌", "┬", "┐"))
print(row(
    [" Подарок", "Кол-во", "Закуп/шт", "Продажа/шт", "Профит/шт", "Итого", "Маржа"],
    aligns_h,
))
print(hline("├", "┼", "┤"))

shown = 0
for r in rows_data:
    if not r["active"]:
        continue
    shown += 1
    print(row(
        [
            " " + r["name"],
            money(r["qty"]),
            money(r["buy"]),
            money(r["sell"]),
            money(r["profit_one"]),
            money(r["total_profit"]),
            pct(r["margin"]),
        ],
        aligns_d,
    ))

if shown == 0:
    print(row(
        [" (нет позиций — впиши qty)", "", "", "", "", "", ""],
        aligns_d,
    ))

print(hline("├", "┼", "┤"))
print(row(
    [
        " ИТОГО",
        money(sum_qty),
        money(sum_buy),
        money(sum_sell),
        "",
        money(sum_profit),
        pct(sum_margin),
    ],
    aligns_d,
))
print(hline("└", "┴", "┘"))

print()
print("  Вложено:   {:>14}".format(money(sum_buy)))
print("  Получено:  {:>14}".format(money(sum_sell)))
net_label = "Чистыми:" if sum_profit >= 0 else "Убыток:"
print("  {:<10} {:>14}    (маржа {})".format(net_label, money(sum_profit), pct(sum_margin)))
print()
print("  Колонки: qty — сколько штук,  buy — закуп за 1 шт,  sell — продажа за 1 шт")
print("  Итого = (продажа − закуп) × количество")
