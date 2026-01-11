import math
import dash
from dash import html, dcc
import dash_cytoscape as cyto
from dash.dependencies import Input, Output, State
import dash_bootstrap_components as dbc

def generate_flower_graph_elements(k, n, base_radius=2.0, layer_spacing=1.5):
    elements = []
    scale = 50
    angle_step = 2 * math.pi / n

    for layer in range(k + 1):
        radius = base_radius + layer * layer_spacing
        offset = layer * (angle_step / 2.0)
        for i in range(n):
            theta = i * angle_step + offset
            x = radius * math.cos(theta) * scale
            y = radius * math.sin(theta) * scale
            node_id = f"{layer}-{i}"
            elements.append({
                'data': {'id': node_id, 'label': node_id},
                'position': {'x': x, 'y': y},
                'classes': ''
            })

    for layer in range(k + 1):
        for i in range(n):
            source = f"{layer}-{i}"
            target = f"{layer}-{(i + 1) % n}"
            elements.append({
                'data': {'id': f"{source}-{target}", 'source': source, 'target': target}
            })

    for layer in range(1, k + 1):
        for i in range(n):
            source = f"{layer}-{i}"
            target1 = f"{layer-1}-{i}"
            target2 = f"{layer-1}-{(i + 1) % n}"
            elements.append({
                'data': {'id': f"{source}-{target1}", 'source': source, 'target': target1}
            })
            elements.append({
                'data': {'id': f"{source}-{target2}", 'source': source, 'target': target2}
            })

    vertex_count = (k + 1) * n
    edge_count = (k + 1) * n + 2 * k * n
    return elements, vertex_count, edge_count

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])

default_stylesheet = [
    {
        'selector': 'node',
        'style': {
            'label': 'data(label)',
            'background-color': 'lightgrey',
            'width': 20,
            'height': 20,
            'font-size': '10px',
            'text-valign': 'center',
            'text-halign': 'center'
        }
    },
    {
        'selector': 'edge',
        'style': {
            'line-color': 'white',
            'width': 2
        }
    }
]

initial_k = 2
initial_n = 5
elements, vertex_count, edge_count = generate_flower_graph_elements(initial_k, initial_n)

app.layout = dbc.Container([
    html.H2("\U0001F33C Interactive Flower Graph", className="text-center mt-3 mb-4 text-info"),

    dbc.Row([
        dbc.Col([
            dbc.Label("Enter k (layers):"),
            dcc.Input(id='input-k', type='number', value=initial_k, min=1, step=1, className="form-control")
        ], width=3),
        dbc.Col([
            dbc.Label("Enter n (points per layer):"),
            dcc.Input(id='input-n', type='number', value=initial_n, min=3, step=1, className="form-control")
        ], width=3),
        dbc.Col([
            html.Br(),
            dbc.Button("Regenerate Graph", id="regenerate", color="primary", className="me-2"),
            dbc.Button("Clear Colors", id="clear-colors", color="danger")
        ], width=6)
    ], className="mb-4"),

    dbc.Row([
        dbc.Col([
            html.P("Number of Vertices: V = (k + 1) * n", className="text-light"),
            html.P(id="vertex-count", children=f"V = {vertex_count}", className="text-success"),
            html.P("Number of Edges: E = (k + 1) * n + 2k * n", className="text-light"),
            html.P(id="edge-count", children=f"E = {edge_count}", className="text-success")
        ], width=4),
        dbc.Col([
            cyto.Cytoscape(
                id='flower-graph',
                elements=elements,
                style={'width': '100%', 'height': '700px', 'border': 'solid 2px white'},
                layout={'name': 'preset'},
                stylesheet=default_stylesheet
            )
        ], width=8)
    ]),

    dcc.Store(id='color-turn', data='blue')
], fluid=True)

@app.callback(
    [Output('flower-graph', 'elements'),
     Output('vertex-count', 'children'),
     Output('edge-count', 'children')],
    [Input('regenerate', 'n_clicks')],
    [State('input-k', 'value'), State('input-n', 'value')]
)
def regenerate_graph(n_clicks, k, n):
    if k is None or n is None:
        k, n = initial_k, initial_n
    elements, vertex_count, edge_count = generate_flower_graph_elements(k, n)
    return elements, f"V = {vertex_count}", f"E = {edge_count}"

@app.callback(
    [Output('flower-graph', 'stylesheet'),
     Output('color-turn', 'data')],
    [Input('flower-graph', 'tapNodeData'),
     Input('clear-colors', 'n_clicks')],
    [State('flower-graph', 'stylesheet'),
     State('color-turn', 'data')],
    prevent_initial_call=True
)
def update_or_clear_stylesheet(tap_node, clear_clicks, current_stylesheet, current_turn):
    ctx = dash.callback_context
    if not ctx.triggered:
        return current_stylesheet, current_turn

    triggered_id = ctx.triggered[0]['prop_id'].split('.')[0]

    if triggered_id == 'clear-colors':
        return default_stylesheet, 'blue'

    if tap_node is None:
        return current_stylesheet, current_turn

    node_id = tap_node['id']
    new_rule = {
        'selector': f'node[id = "{node_id}"]',
        'style': {'background-color': current_turn}
    }
    new_stylesheet = [rule for rule in current_stylesheet if rule.get('selector') != new_rule['selector']]
    new_stylesheet.append(new_rule)
    next_turn = 'red' if current_turn == 'blue' else 'blue'
    return new_stylesheet, next_turn

if __name__ == '__main__':
    app.run(debug=True)
