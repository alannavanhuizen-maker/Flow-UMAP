import matplotlib.pyplot as plt
import pandas as pd


def plot_umap(
    df: pd.DataFrame,
    color_by: str,
    ax=None,
    cmap: str = "tab20",
    alpha: float = 0.5,
    s: int = 2,
):
    if ax is None:
        _, ax = plt.subplots(figsize=(8, 6))

    is_categorical = df[color_by].dtype == object or df[color_by].nunique() < 20
    if is_categorical:
        for label, grp in df.groupby(color_by):
            ax.scatter(grp["UMAP1"], grp["UMAP2"], label=label, alpha=alpha, s=s)
        ax.legend(markerscale=4, bbox_to_anchor=(1.05, 1), loc="upper left")
    else:
        sc = ax.scatter(df["UMAP1"], df["UMAP2"], c=df[color_by], cmap=cmap, alpha=alpha, s=s)
        plt.colorbar(sc, ax=ax, label=color_by)

    ax.set_xlabel("UMAP1")
    ax.set_ylabel("UMAP2")
    ax.set_title(f"UMAP colored by {color_by}")
    return ax
