import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from pathlib import Path


def plot_features_importance(importance, col_names, title, save_path=None):
    """
    Plot feature importance using horizontal bars.
    Optionally save the figure.
    """

    importances = pd.Series(
        data=importance,
        index=col_names
    ).sort_values(ascending=False)

    plt.figure(figsize=(10, 6))

    plt.grid(color='k', linestyle='-', linewidth=0.1)

    sns.barplot(
        y=importances.index,
        x=importances.values,
        color='red',
        alpha=0.9,
        orient='h'
    )

    plt.title(title, fontsize=16)
    plt.xlabel('Importance')
    plt.ylabel('Feature Name')
    sns.despine(left=True, bottom=True)
    plt.tight_layout()

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(
        save_path,
        dpi=300,
        bbox_inches="tight",
        transparent=True
        )

    plt.show()
    plt.close()