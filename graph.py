import matplotlib.pyplot as plt

from analysis import METRICS

LABELS = {"rpm": "RPM", "boost_kpa": "Boost (kPa)"}


def plot_session(df, title="Sessione"):
    cols = [c for c in METRICS if c in df.columns]
    fig, axes = plt.subplots(len(cols), 1, sharex=True, figsize=(10, 3.5 * len(cols)))
    axes = [axes] if len(cols) == 1 else axes
    for ax, c in zip(axes, cols):
        ax.plot(df["time_s"], df[c], label=LABELS[c])
        ax.axhline(df[c].mean(), color="red", linestyle="--",
                   label=f"media: {df[c].mean():.0f}")
        ax.set_ylabel(LABELS[c])
        ax.legend()
        ax.grid(True)
    axes[-1].set_xlabel("Tempo (s)")
    fig.suptitle(title)
    plt.tight_layout()
    plt.show()


def plot_compare(sessions):
    """sessions: dict {nome: DataFrame}"""
    cols = [c for c in METRICS if all(c in d.columns for d in sessions.values())]
    fig, axes = plt.subplots(len(cols), 1, sharex=True, figsize=(10, 3.5 * len(cols)))
    axes = [axes] if len(cols) == 1 else axes
    for ax, c in zip(axes, cols):
        for name, d in sessions.items():
            ax.plot(d["time_s"], d[c], label=name)
        ax.set_ylabel(LABELS[c])
        ax.legend()
        ax.grid(True)
    axes[-1].set_xlabel("Tempo (s)")
    plt.tight_layout()
    plt.show()