
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from sqlalchemy import text
from backend.database import engine


def create_stock_chart(symbol):

    query = text("""
        SELECT stock_date, open_price, high_price,
               low_price, close_price, volume
        FROM stock_data
        WHERE symbol = :symbol
        ORDER BY stock_date
    """)

    with engine.connect() as connection:
        df = pd.read_sql(
            query,
            connection,
            params={"symbol": symbol.upper()}
        )

    if df.empty:
        return None

    df["moving_average"] = df["close_price"].rolling(3).mean()
    df["returns"] = df["close_price"].pct_change() * 100

    df["trend"] = df["close_price"].diff().apply(
        lambda x: "Uptrend" if x > 0
        else ("Downtrend" if x < 0 else "No Change")
    )

    # Four charts with separate legends
    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=(
            "Stock Price & Moving Average",
            "Trading Volume",
            "Daily Returns (%)",
            "Trend Analysis"
        ),
        vertical_spacing=0.20,
        horizontal_spacing=0.12
    )

    # Chart 1: Stock Price
    fig.add_trace(
        go.Scatter(
            x=df["stock_date"],
            y=df["open_price"],
            name="Open Price",
            line=dict(color="#D94F5C", width=2),
            legend="legend"
        ),
        row=1, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=df["stock_date"],
            y=df["close_price"],
            name="Close Price",
            line=dict(color="#12A89D", width=2),
            legend="legend"
        ),
        row=1, col=1
    )

    fig.add_trace(
        go.Scatter(
            x=df["stock_date"],
            y=df["moving_average"],
            name="Moving Average",
            line=dict(color="#E69A32", width=2, dash="dash"),
            legend="legend"
        ),
        row=1, col=1
    )

    # Chart 2: Volume
    fig.add_trace(
        go.Bar(
            x=df["stock_date"],
            y=df["volume"],
            name="Trading Volume",
            marker_color="#193B63",
            legend="legend2"
        ),
        row=1, col=2
    )

    # Chart 3: Returns
    positive = df["returns"].clip(lower=0)
    negative = df["returns"].clip(upper=0)

    fig.add_trace(
        go.Bar(
            x=df["stock_date"],
            y=positive,
            name="Positive Returns",
            marker_color="#12A89D",
            legend="legend3"
        ),
        row=2, col=1
    )

    fig.add_trace(
        go.Bar(
            x=df["stock_date"],
            y=negative,
            name="Negative Returns",
            marker_color="#D94F5C",
            legend="legend3"
        ),
        row=2, col=1
    )

    # Chart 4: Trend Analysis
    trend_colors = {
        "Uptrend": "#12A89D",
        "Downtrend": "#D94F5C",
        "No Change": "#E69A32"
    }

    for trend, color in trend_colors.items():

        trend_df = df[df["trend"] == trend]

        fig.add_trace(
            go.Scatter(
                x=trend_df["stock_date"],
                y=trend_df["close_price"],
                mode="markers+lines",
                name=trend,
                line=dict(color=color, width=2),
                marker=dict(size=8),
                legend="legend4"
            ),
            row=2, col=2
        )

    # Professional white dashboard
    fig.update_layout(
        title=dict(
            text=f"{symbol.upper()} - Financial Stock Analysis",
            x=0.5,
            font=dict(size=25, color="#101C3A")
        ),
        height=950,
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Arial",
            color="#193B63"
        ),
        margin=dict(l=45, r=35, t=100, b=50),
        barmode="relative",

        # Separate legend for Chart 1
        legend=dict(
            x=0.02, y=0.96,
            bgcolor="#F4F7FB",
            bordercolor="#193B63",
            borderwidth=1,
            font=dict(color="#101C3A", size=10)
        ),

        # Separate legend for Chart 2
        legend2=dict(
            x=0.56, y=0.96,
            bgcolor="#F4F7FB",
            bordercolor="#193B63",
            borderwidth=1,
            font=dict(color="#101C3A", size=10)
        ),

        # Separate legend for Chart 3
        legend3=dict(
            x=0.02, y=0.43,
            bgcolor="#F4F7FB",
            bordercolor="#193B63",
            borderwidth=1,
            font=dict(color="#101C3A", size=10)
        ),

        # Separate legend for Chart 4
        legend4=dict(
            x=0.56, y=0.43,
            bgcolor="#F4F7FB",
            bordercolor="#193B63",
            borderwidth=1,
            font=dict(color="#101C3A", size=10)
        )
    )

    fig.update_xaxes(
        showgrid=True,
        gridcolor="#E5EAF1",
        linecolor="#193B63"
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#E5EAF1",
        linecolor="#193B63"
    )

    chart_html = fig.to_html(
        full_html=False,
        include_plotlyjs="cdn"
    )

    # Stock values table
    table_html = df.round(2).to_html(
        index=False,
        classes="stock-table",
        border=0
    )

    return f"""
    <html>
    <head>
        <title>{symbol.upper()} Stock Analysis</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #F4F7FB;
                margin: 0;
                padding: 25px;
                color: #101C3A;
            }}

            h1 {{
                text-align: center;
                color: #101C3A;
                padding: 15px;
            }}

            h2 {{
                color: #193B63;
                margin-top: 30px;
            }}

            .chart-container {{
                background: #FFFFFF;
                padding: 15px;
                border-radius: 14px;
                box-shadow: 0 4px 15px #193B6320;
                border: 1px solid #E5EAF1;
            }}

            .stock-table {{
                width: 100%;
                border-collapse: collapse;
                background: #FFFFFF;
                color: #101C3A;
                margin-top: 15px;
                border-radius: 10px;
                overflow: hidden;
            }}

            .stock-table th {{
                background: #193B63;
                color: #FFFFFF;
                padding: 13px;
            }}

            .stock-table td {{
                padding: 11px;
                text-align: center;
                border-bottom: 1px solid #E5EAF1;
            }}

            .stock-table tr:hover {{
                background: #EAF5F5;
            }}
        </style>
    </head>

    <body>

        <h1>{symbol.upper()} Stock Analysis Dashboard</h1>

        <div class="chart-container">
            {chart_html}
        </div>

        <h2>Stock Values</h2>

        {table_html}

    </body>
    </html>
    """
