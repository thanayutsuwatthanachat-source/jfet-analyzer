"""Run from the repository root: python analyze.py --help."""
import argparse
from pathlib import Path

from matplotlib.figure import Figure

from src.jfet_model import current, curve
from src.self_bias import solve


def plot(points, q, args):
    fig = Figure(figsize=(8, 5), layout="constrained")
    ax = fig.subplots()
    ax.plot(*zip(*points), color="#00766c", lw=3,
            label=f"Shockley: IDSS = {args.idss:g} mA, VP = {args.vp:g} V")
    if q.valid and points[0][0] <= q.vgs <= points[-1][0]:
        ax.scatter(q.vgs, q.id_ma, color="#c34c12", s=70, zorder=3,
                   label=f"Q: ({q.vgs:.4g} V, {q.id_ma:.4g} mA)")
    ax.set(xlabel="Gate-source voltage VGS (V)", ylabel="Drain current ID (mA)",
           title="N-channel JFET | Transfer characteristic")
    ax.set_ylim(bottom=0)
    ax.grid(alpha=0.22)
    ax.legend()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=160, format="png")


def main():
    parser = argparse.ArgumentParser(description="N-channel JFET DC analyzer")
    for name, unit, default in (("idss", "mA", 8), ("vp", "V", -4),
                                ("vgs", "V", -2), ("vdd", "V", 15),
                                ("rd", "kOhm", 2), ("rs", "kOhm", 1)):
        parser.add_argument("--" + name, type=float, default=default,
                            help=f"{name.upper()} in {unit} (default: {default})")
    parser.add_argument("--sweep", nargs=2, type=float, metavar=("START", "STOP"),
                        help="VGS interval in V (default: VP to 0)")
    parser.add_argument("--output", type=Path, default=Path("outputs/run.png"),
                        help="PNG destination")
    a = parser.parse_args()
    try:
        drain = current(a.idss, a.vp, a.vgs)
        points = curve(a.idss, a.vp, *(a.sweep or (a.vp, 0)))
        q = solve(a.idss, a.vp, a.vdd, a.rd, a.rs)
        plot(points, q, a)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    mode = "cutoff" if a.vgs <= a.vp else "saturation assumed"
    print(f"Transfer: VGS = {a.vgs:g} V, ID = {drain:.6g} mA ({mode})")
    if q.valid:
        print(f"Saturation: IDQ = {q.id_ma:.6g} mA, VGSQ = {q.vgs:.6g} V, VDSQ = {q.vds:.6g} V")
    else:
        print("WARNING: Model not applicable. No verified Q-point.")
        print(f"Candidate VDS = {q.vds:.6g} V < VGS - VP = {q.minimum_vds:.6g} V")
    print(f"Plot: {a.output.as_posix()}")


if __name__ == "__main__":
    main()
