"""Command-line entry points with explicit analysis policies."""

import argparse
from pathlib import Path

from .fitting import fit_lattice_parameters
from .io import DEFAULT_LOG_ROOT, ROOT, make_csv_from_log, summarize_samples
from .provenance import write_manifest


def analysis_main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze archived cubic TiCN thermal expansion logs."
    )
    parser.add_argument("--log-root", type=Path, default=DEFAULT_LOG_ROOT)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--window-ps", type=float, default=15)
    parser.add_argument("--timestep-ps", type=float, default=0.001)
    parser.add_argument("--cells-per-axis", type=int, default=8)
    parser.add_argument("--max-temperature", type=int, default=2500)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    try:
        samples = make_csv_from_log(
            args.output_dir / "samples.csv",
            args.log_root,
            args.cells_per_axis,
            args.max_temperature,
        )
        summary = summarize_samples(samples, args.window_ps, args.timestep_ps)
        fits = fit_lattice_parameters(summary)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    summary.to_csv(args.output_dir / "plateau_summary.csv", index=False)
    fits.to_csv(args.output_dir / "fits.csv", index=False)
    settings = {k: v for k, v in vars(args).items() if k not in ("log_root", "output_dir")}
    write_manifest(
        args.output_dir,
        list(args.log_root.glob("*/temp_v1.log")),
        dict(settings, workflow="sample", reference="measured"),
    )
    print(f"Wrote {len(summary)} plateau summaries and fits to {args.output_dir}")


def figures_main() -> None:
    parser = argparse.ArgumentParser(description="Generate TiCN Figures 1b and 5–7.")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results" / "paper_figures")
    parser.add_argument("--log-root", type=Path, default=DEFAULT_LOG_ROOT)
    parser.add_argument(
        "--legacy-rounding",
        action="store_true",
        help="Reproduce historical intermediate rounding for published tables",
    )
    args = parser.parse_args()
    import matplotlib

    matplotlib.use("Agg")
    from .paper import generate_paper_figures

    try:
        generate_paper_figures(args.output_dir, args.log_root, args.legacy_rounding)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Generated Figures 1b and 5–7 in {args.output_dir}")
    print("Figures 1a and 2–4 require source data not present in this repository.")
