"""Exercise all three menu options through the CLI entry point."""

import gzip
import subprocess
import sys
from pathlib import Path


def test_one_cli_session_explores_the_same_graph_in_three_ways(tmp_path):
    dataset = tmp_path / "tiny.tsv.gz"
    with gzip.open(dataset, "wt", encoding="utf-8") as stream:
        stream.write(
            "Start_Page\tFinal\tlink\t20\n"
            "Start_Page\tVia\tlink\t80\n"
            "Via\tFinal\tlink\t90\n"
            "Via\tOther\tlink\t10\n"
            "Final\tStart_Page\tlink\t10\n"
        )

    result = subprocess.run(
        [sys.executable, str(Path(__file__).with_name("cli.py")), str(dataset), "--min-count", "10"],
        input="1\nStart Page\n2\nStart Page\nFinal\n3\nStart Page\n3\n0\n",
        text=True,
        capture_output=True,
        check=True,
    )

    output = result.stdout
    assert output.count("Loading the Clickstream graph") == 1
    assert "Top 2 next hops from Start_Page\n  Via (80 observed clicks)\n  Final (20 observed clicks)" in output
    assert "Fewest clicks (BFS) — Start_Page -> Final\n  1 click, modeled probability 20%" in output
    assert (
        "Highest probability (Dijkstra) — Start_Page -> Via -> Final\n"
        "  2 clicks, modeled probability 72%"
    ) in output
    assert "1 click — 2 articles (Final, Via)\n2 clicks — 1 article (Other)" in output
    assert "3 clicks —" not in output
