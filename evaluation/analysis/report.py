
import json
import matplotlib.pyplot as plt


def write_json(path, data):

    path.write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


def make_charts(summary, output_path):

    names = [
        row["system_name"]
        for row in summary
    ]

    quality = [
        row["answer_quality"] or 0
        for row in summary
    ]

    execution_time = [
        row["average_execution_time_seconds"] or 0
        for row in summary
    ]

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))

    axes[0].bar(names, quality)
    axes[0].set_title("Answer Quality")
    axes[0].set_ylabel("Required-Fact Coverage")
    axes[0].set_ylim(0, 1)
    axes[0].tick_params(axis="x", rotation=15)

    axes[1].bar(names, execution_time)
    axes[1].set_title("Average Execution Time")
    axes[1].set_ylabel("Seconds")
    axes[1].tick_params(axis="x", rotation=15)

    fig.tight_layout()
    fig.savefig(output_path, dpi=160)
    plt.close(fig)
