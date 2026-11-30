"""Export the opioid policy report figures and tables from prepared inputs."""

import argparse
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

from analyze_policy import run
from compare_state_results import CONTROL_COUNT, EXCLUDE, STUDIES, summarize
from plot_state_comparison import draw_did


def export_figures_and_tables(inputs, output):
    output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        # Run both baselines with the shared policy and control-selection rules.
        folders = {}
        for state, (fips, intervention) in STUDIES.items():
            folder = Path(temporary) / state.lower()
            run(inputs, folder, fips, intervention, EXCLUDE, CONTROL_COUNT)
            folders[state] = folder

        # Build the report tables and the combined DiD figure from the same runs.
        estimates, robustness, _, _, trends = summarize(inputs, folders)
        estimates.to_csv(output / "baseline_results.csv", index=False, float_format="%.8f")
        robustness.to_csv(output / "sensitivity_results.csv", index=False, float_format="%.8f")
        draw_did(trends, estimates, output / "difference_in_differences.png")

        # Export the treated-state pre/post figures for the report appendix.
        for state, folder in folders.items():
            copyfile(folder / "appendix_pre_post.png", output / f"{state.lower()}_pre_post.png")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path("outputs"))
    parser.add_argument("--output", type=Path, default=Path("outputs/proposal_figures"))
    args = parser.parse_args()
    export_figures_and_tables(args.inputs, args.output)


if __name__ == "__main__":
    main()
