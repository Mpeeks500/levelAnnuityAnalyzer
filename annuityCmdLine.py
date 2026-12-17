import argparse

from annuityVisualizer import plot_values
from annuityFunctions import level_annuity_accumulated_values as av, level_annuity_present_values as pv


def create_args_parser():
    parser = argparse.ArgumentParser(description="Analyze level annuity values")
    parser.add_argument("n", type=int, help="Number of payment periods")
    parser.add_argument("i", type=float, help="Interest rate per period")
    parser.add_argument(
        "payment",
        type=float,
        nargs="?",
        default=1.0,
        help="Payment amount (default: 1.0)",
    )
    parser.add_argument(
        "type",
        choices=("accumulated", "present"),
        nargs="?",
        default="present",
        help="Annuity value type (default: present)",
    )
    return parser


if __name__ == "__main__":
    args = create_args_parser().parse_args()
    if args.type == "accumulated":
        values = av(args.payment, args.n, args.i)
        plot_values(values, "av")
    else:
        values = pv(args.payment, args.n, args.i)
        plot_values(values, "pv")
