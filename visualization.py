import plotly.express as px

def sentiment_chart(df):

    fig = px.pie(
        df,
        names='Sentiment',
        values='Count',
        title='Employee Sentiment Distribution'
    )

    return fig

def department_chart(df):

    fig = px.bar(
        df,
        x='Department',
        y='Employees',
        text='Employees',
        title='Department-wise Employee Distribution'
    )

    return fig