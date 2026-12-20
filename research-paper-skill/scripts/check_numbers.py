"""Recalculate throughput, score changes and two-factor contrasts from supplied values."""
import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def decimal_value(value):
    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("请输入十进制数字") from exc
    if not number.is_finite() or abs(number) > Decimal("1e20"):
        raise argparse.ArgumentTypeError("请输入合理的有限数值")
    return number


def rounded(value):
    return format(value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP), "f")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    latency = sub.add_parser("rate", help="由整批平均毫秒数计算串行 FPS")
    latency.add_argument("ms", type=decimal_value)
    latency.add_argument("--batch", type=int, default=1)
    for operation, names in (("diff", ["before", "after"]),
                             ("interaction", ["none", "a", "b", "both"])):
        action = sub.add_parser(operation)
        for name in names:
            action.add_argument(name, type=decimal_value)
        action.add_argument("--unit", choices=("fraction", "percent"), required=True)
    args = parser.parse_args()
    if args.op == "rate":
        if args.ms < Decimal("1e-12") or not 1 <= args.batch <= 1000000:
            parser.error("检查批量和毫秒数，须为合理的正值")
        print("FPS =", rounded(Decimal(1000 * args.batch) / args.ms))
        return
    names = ("before", "after") if args.op == "diff" else ("none", "a", "b", "both")
    factor = Decimal(100) if args.unit == "fraction" else Decimal(1)
    scores = [getattr(args, name) * factor for name in names]
    if not all(0 <= x <= 100 for x in scores):
        parser.error("指标应在 0–1 或 0–100 之间，请核实量纲")
    if args.op == "diff":
        before, after = scores
        print("差值（百分点）=", rounded(after - before))
        if before == 0:
            print("基线为零，相对变化未定义")
        else:
            print("相对变化 =", rounded(100 * (after - before) / before) + "%")
        return
    none, a, b, both = scores
    print("单位为百分点")
    print("仅 A =", rounded(a - none))
    print("仅 B =", rounded(b - none))
    print("联合相对基线 =", rounded(both - none))
    print("B 启用时 A 的效应 =", rounded(both - b))
    print("交互量 =", rounded((both - b) - (a - none)))


if __name__ == "__main__":
    main()
