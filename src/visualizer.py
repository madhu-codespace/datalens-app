import plotly.express as px
import plotly.figure_factory as ff

def plot_correlation(df):
    """Generates a correlation heatmap."""
    num_df = df.select_dtypes(include=[float, int])
    corr = num_df.corr()
    fig = px.imshow(corr, text_auto=True, aspect="auto", 
                    title="Feature Correlation Heatmap",
                    color_continuous_scale='RdBu_r')
    return fig

def plot_distribution(df, column):
    """Generates a histogram for a selected column."""
    fig = px.histogram(df, x=column, marginal="box", 
                        title=f"Distribution of {column}",
                        nbins=30)
    return fig