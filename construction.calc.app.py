import dash
from dash import html, dcc, Output, Input, State
import dash_bootstrap_components as dbc
base_cost={"Grey Structure":
         {"Premium":3300, "Standard":2850,"Basic":2500},
         "Finished House":
         {"Premium":6500,"Standard":4500,"Basic":3500},
         "Fully Furnished":
         {"Premium":9500,"Standard":7500,"Basic":5800}
         }
city_multiplier={"Lahore":1,
                 "Karachi":1.1,
                 "Islamabad":1.2,
                 }
grades={"1":"Premium",
           "2":"Standard",
           "3":"Basic",
           }
cities={"1":"Lahore",
          "2":"Karachi",
          "3":"Islamabad",
          }
constructions={"1":"Grey Structure",
             "2":"Finished House",
                  "3":"Fully Furnished"
                  }
def calculate_cost(area,construction_choice,grade_choice,city_choice):
    c_type=constructions.get(construction_choice)
    material=grades.get(grade_choice)
    city=cities.get(city_choice)
    per_sq=base_cost[c_type][material]
    total_s=area*per_sq*city_multiplier[city]
    total=round(total_s,2)
    data={"construction_type":c_type,
          "material_grade":material,
          "city":city,
          "area":area,
          "base_rate":per_sq,
          "city_multiplier":city_multiplier[city],
          "total_cost":total}
    return data,None
app=dash.Dash(__name__,suppress_callback_exceptions=True,external_stylesheets=[dbc.themes.DARKLY])
app.title="Construction Cost Calculator"
page_bg={"background":"linear-gradient(to bottom,#1c1c1e,#2a2a2c)","minHeight":"100vh","padding":"20px"}
card_style={"background":"linear-gradient(to bottom,#2c2c2e,#1f1f21)","padding":"20px","borderRadius":"14px","boxShadow":"0px 0px 15px #000000"}
gold="#d4af37"
app.layout=dbc.Container([
    html.H1("🏠 Construction Cost Calculator",className="text-center mb-4",style={"color":gold,"fontWeight":"bold"}),
    dcc.Tabs(id="tabs",value="tab_calc",children=[
        dcc.Tab(label="Calculator",value="tab_calc",style={"fontWeight":"bold","color":gold}),
        dcc.Tab(label="Rates Menu",value="tab_rates",style={"fontWeight":"bold","color":gold})
    ],className="mb-3"),
    html.Div(id="tabs_content")
],fluid=True,style=page_bg)
@app.callback(Output("tabs_content","children"),Input("tabs","value"))
def render_tab(tab):
    if tab=="tab_calc":
        return dbc.Row([dbc.Col(dbc.Card(dbc.CardBody([
            html.H4("Enter Details",className="text-center",style={"color":gold}),
            dbc.Row([dbc.Col([dbc.Label("Total Covered Area (sq.ft):",style={"color":"#dcdcdc"}),dbc.Input(id="area",type="number",placeholder="Enter area",style={"background":"#fbf3f3"})],width=6,className="mb-3"),
                     dbc.Col([dbc.Label("City:",style={"color":"#dcdcdc"}),dcc.Dropdown(id="city",options=[{"label":"Lahore","value":"1"},{"label":"Karachi","value":"2"},{"label":"Islamabad","value":"3"}],placeholder="Select City",style={"color":"#000"})],width=6,className="mb-3")]),
            dbc.Row([dbc.Col([dbc.Label("Construction Type:",style={"color":"#dcdcdc"}),dcc.Dropdown(id="construction_type",options=[{"label":"Grey Structure","value":"1"},{"label":"Finished House","value":"2"},{"label":"Fully Furnished","value":"3"}],placeholder="Select Construction Type",style={"color":"#000"})],width=6,className="mb-3"),
                     dbc.Col([dbc.Label("Material Grade:",style={"color":"#fffcfc"}),dcc.Dropdown(id="material_grade",options=[{"label":"Premium","value":"1"},{"label":"Standard","value":"2"},{"label":"Basic","value":"3"}],placeholder="Select Grade",style={"color":"#000"})],width=6,className="mb-3")]),
            dbc.Button("Calculate Cost",id="calc_btn",color="secondary",className="mt-2 w-100"),
            html.Hr(style={"borderColor":"#444"}),
            html.Div(id="result")
        ]),style=card_style),width=8,className="mx-auto mt-4")])
    else:
        cards=[]
        for typ,grades in base_cost.items():
            c=dbc.Card(dbc.CardBody([html.H5(typ,className="text-center",style={"color":gold,"fontWeight":"bold"}),
                                     html.P("Premium Grade: Rs "+str(grades['Premium'])+" / sq.ft",className="text-center",style={"color":"#b0aaaa"}),
                                     html.P("Standard Grade: Rs "+str(grades['Standard'])+" / sq.ft",className="text-center",style={"color":"#b0aaaa"}),
                                     html.P("Basic Grade: Rs "+str(grades['Basic'])+" / sq.ft",className="text-center",style={"color":"#b0aaaa"})]),
                        style={"width":"300px","height":"220px","display":"inline-block","margin":"20px","padding":"15px","borderRadius":"14px","background":"linear-gradient(145deg,#2c2c2e,#1c1c1e)","boxShadow":"0px 0px 15px #000"})
            cards.append(c)
        return html.Div(cards,className="text-center d-flex justify-content-center flex-wrap")
@app.callback(Output("result","children"),Input("calc_btn","n_clicks"),State("area","value"),State("construction_type","value"),State("material_grade","value"),State("city","value"))
def show_result(n,area,c_type,grade,city):
    if n and area and c_type and grade and city:
        data,err=calculate_cost(area,c_type,grade,city)
        if err:
            return html.Div(err,style={"color":"red"})
        return dbc.Card(dbc.CardBody([
            html.P("Construction Type : "+data["construction_type"],style={"color":"#000000"}),
            html.P("Material Grade    : "+data["material_grade"],style={"color":"#1e1e1e"}),
            html.P("City              : "+data["city"],style={"color":"#1e1e1e"}),
            html.P("Plot Area         : "+str(data["area"])+" sq.ft",style={"color":"#1e1e1e"}),
            html.P("Base Rate         : Rs "+str(data["base_rate"])+" per sq.ft",style={"color":"#1e1e1e"}),
            html.P("City Multiplier   : "+str(data["city_multiplier"]),style={"color":"#1e1e1e"}),
            html.H4("Total Estimated Cost: Rs "+str(data["total_cost"]),style={"color":gold,"fontWeight":"bold"})
        ]),style={"background":"linear-gradient(to bottom,#d1d1d1,#b8b8b8)","padding":"20px","borderRadius":"14px","marginTop":"15px","boxShadow":"0px 0px 20px #000000"})
    elif n:
        return html.Div("Please fill all fields!",style={"color":"red"})
    return ""
if __name__=="__main__":
    app.run(debug=True)