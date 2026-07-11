import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def draw_line_plot():

    # Import data
    df = pd.read_csv(
        "fcc-forum-pageviews.csv",
        parse_dates=["date"],
        index_col="date"
    )

    # Clean data
    df = df[
        (df["value"] >= df["value"].quantile(0.025)) &
        (df["value"] <= df["value"].quantile(0.975))
    ]

    # Create line plot
    fig, ax = plt.subplots(figsize=(15, 5))

    ax.plot(df.index, df["value"])

    ax.set_title(
        "Daily freeCodeCamp Forum Page Views 5/2016-12/2019"
    )
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    return fig


def draw_bar_plot():

    # Import data
    df = pd.read_csv(
        "fcc-forum-pageviews.csv",
        parse_dates=["date"]
    )

    # Clean data
    df = df[
        (df["value"] >= df["value"].quantile(0.025)) &
        (df["value"] <= df["value"].quantile(0.975))
    ]

    # Add year and month columns
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    # Calculate average views per month
    df_bar = (
        df.groupby(["year", "month"])["value"]
        .mean()
        .unstack()
    )

    # Create bar plot
    fig = df_bar.plot(
        kind="bar",
        figsize=(12, 8)
    ).figure

    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(
        title="Months",
        labels=[
            "January",
            "February",
            "March",
            "April",
            "May",
            "June",
            "July",
            "August",
            "September",
            "October",
            "November",
            "December"
        ]
    )

    return fig


def draw_box_plot():

    # Import data
    df = pd.read_csv(
        "fcc-forum-pageviews.csv",
        parse_dates=["date"]
    )

    # Clean data
    df = df[
        (df["value"] >= df["value"].quantile(0.025)) &
        (df["value"] <= df["value"].quantile(0.975))
    ]

    # Prepare data
    df_box = df.copy()

    df_box["year"] = df_box["date"].dt.year
    df_box["month"] = df_box["date"].dt.strftime("%b")

    # Order months correctly
    month_order = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec"
    ]

    df_box["month"] = pd.Categorical(
        df_box["month"],
        categories=month_order,
        ordered=True
    )

    # Create plots
    fig, axes = plt.subplots(1, 2, figsize=(15, 5))

    sns.boxplot(
        data=df_box,
        x="year",
        y="value",
        ax=axes[0]
    )

    axes[0].set_title(
        "Year-wise Box Plot (Trend)"
    )
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")


    sns.boxplot(
        data=df_box,
        x="month",
        y="value",
        ax=axes[1]
    )

    axes[1].set_title(
        "Month-wise Box Plot (Seasonality)"
    )
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")


    return fig