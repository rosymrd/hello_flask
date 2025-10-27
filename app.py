# Import packages
from dash import Dash, html, dash_table, dcc, callback, Output, Input 
import pandas as pd 
import plotly.express as px 

# Incorporate data 
df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminder2007.csv') 

# Initialize the app - incorporate css
# Ini adalah CSS eksternal yang memberikan tata letak grid 12-kolom dasar
external_stylesheets = ['https://codepen.io/chriddyp/pen/bWLwgP.css'] 
app = Dash(__name__, external_stylesheets=external_stylesheets) 

# App layout
app.layout = html.Div([ 
    html.Div(className='row',
             children='My First App with Data, Graph, and Controls',
             style={'textAlign': 'center', 'color': 'blue', 'fontSize': 30}), 

    html.Div(className='row',
             children=[ 
                 dcc.RadioItems(options=['pop','lifeExp', 'gdpPercap'],
                                value='lifeExp', 
                                inline=True,
                                id='my-radio-buttons-final') 
             ]), 

    html.Div(className='row',
             children=[ 
                 # Kolom kiri (6 dari 12 kolom) untuk tabel
                 html.Div(className='six columns',
                          children=[ 
                              dash_table.DataTable(data=df.to_dict('records'), 
                                                   page_size=11,
                                                   style_table= {'overflowX': 'auto'}) 
                          ]), 
                 # Kolom kanan (6 dari 12 kolom) untuk grafik
                 html.Div(className='six columns',
                          children=[ 
                              dcc.Graph(figure={}, id='histo-chart-final') 
                          ]) 
             ]) 
]) 

# Add controls to build the interaction 
@callback( 
    Output(component_id='histo-chart-final', component_property='figure'),
    Input(component_id='my-radio-buttons-final', component_property='value')
)
def update_graph(col_chosen): 
    fig = px.histogram(df, x='continent', y=col_chosen, histfunc='avg')
    return fig 

# Run the app
if __name__ == '__main__': 
    # Tetap gunakan port alternatif (8080)
    app.run(debug=True, port=8080)