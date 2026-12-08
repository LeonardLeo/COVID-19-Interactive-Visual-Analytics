"""Historical COVID-19 policy and reported-outcome dashboard."""
from pathlib import Path
from dash import Dash, Input, Output, dcc, html, dash_table
import plotly.express as px
import plotly.graph_objects as go
from data import METRICS, load_data, slice_view, quality_summary, reporting_coverage

ROOT=Path(__file__).resolve().parent
DATA_DIR=ROOT/"data" if (ROOT/"data").is_dir() else ROOT.parent/"dataset"
PALETTE=["#245a83","#b66b25","#13786b","#8a669f","#627e42","#be5664"]


def style_figure(fig, title):
    fig.update_layout(template="plotly_white",title=title,margin=dict(l=32,r=24,t=54,b=36),
        font=dict(family="Arial, sans-serif",color="#263447",size=13),
        paper_bgcolor="#ffffff",plot_bgcolor="#ffffff",
        legend=dict(orientation="h",y=-.24))
    return fig


def empty_figure(message):
    fig=go.Figure()
    fig.add_annotation(text=message,x=.5,y=.5,xref="paper",yref="paper",showarrow=False)
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return style_figure(fig,"No observations")


def figures(frame,metric,date,region,countries):
    snap,observed,selected=slice_view(frame,metric,date,region,countries)
    label=METRICS[metric]
    if observed.empty:
        map_fig=empty_figure("No reported values for this selection")
    else:
        map_fig=px.choropleth(observed,locations="CountryCode",color=metric,
                              hover_name="CountryName",color_continuous_scale="Blues",
                              labels={metric:label},projection="natural earth")
        map_fig.update_geos(showframe=False,showcoastlines=True,showland=True,landcolor="#edf2ef",fitbounds="locations" if region not in {"All regions","Multiple regions","Unmapped"} else False)
        map_fig=style_figure(map_fig,f"{label.split(' (')[0]} · {date}")
        map_fig.update_layout(margin=dict(l=16,r=16,t=54,b=85),coloraxis_colorbar=dict(orientation="h",x=.5,xanchor="center",y=-.12,yanchor="top",len=.75,thickness=12,title=dict(text="")))
    if selected.empty or not selected[metric].notna().any():
        trend=empty_figure("Select countries with available observations")
    else:
        trend=px.line(selected,x="Date",y=metric,color="CountryName",markers=False,
                      color_discrete_sequence=PALETTE,line_dash="CountryName",labels={metric:label,"CountryName":"Country"})
        trend.update_traces(connectgaps=False)
        trend.add_vline(x=date,line_dash="dot",line_color="#71817a")
        trend=style_figure(trend,"Country comparison over time")
        trend.update_layout(legend_title_text="Country")
    ranked=observed.sort_values([metric,"CountryName"],ascending=[False,True])
    records=ranked[["CountryName","CountryCode","Region",metric]].rename(columns={metric:"Value"}).to_dict("records")
    return map_fig,trend,records,len(snap),len(observed)



def coverage_figure(frame, metric, region, date):
    daily = reporting_coverage(frame, metric, region)
    if not int(daily.expected.max()):
        return empty_figure("No countries in this region")
    fig = go.Figure()
    for column, label, color in (
        ("reported", "Reported", "#245a83"),
        ("missing", "Row present, value missing", "#d49a47"),
        ("absent", "No country-day row", "#a9b3bf"),
    ):
        fig.add_trace(go.Bar(x=daily.Date, y=daily[column], name=label,
                             marker_color=color,
                             hovertemplate="%{x|%d %b %Y}: %{y} countries<extra>"+label+"</extra>"))
    fig.add_vline(x=date, line_dash="dot", line_color="#263447")
    style_figure(fig, "Reporting coverage by date")
    fig.update_layout(barmode="stack", bargap=0.08, height=310,
                      yaxis_title="Country codes", xaxis_title=None,
                      legend=dict(orientation="h", y=-.24),
                      margin=dict(l=48,r=18,t=52,b=75))
    return fig

def metric_card(label,value,sub):
    return html.Div([html.P(label,className="metric-label"),html.H2(value),html.P(sub,className="muted")],className="metric")


def create_app(frame=None):
    frame=load_data(DATA_DIR) if frame is None else frame
    info=quality_summary(frame)
    dates=sorted(frame.Date.dt.strftime("%Y-%m-%d").unique())
    choices=frame[["CountryCode","CountryName"]].drop_duplicates("CountryCode").sort_values("CountryName")
    countries=[{"label":f"{row.CountryName} ({row.CountryCode})","value":row.CountryCode}
               for row in choices.itertuples(index=False)]
    defaults=[c for c in ["GBR","ITA","USA"] if c in set(choices.CountryCode)]
    if not defaults: defaults=[countries[0]["value"]]
    app=Dash(__name__,title="COVID-19 | Historical Policy Explorer")
    app.layout=html.Main([
        html.Header([html.Div("HISTORICAL DATA EXPLORER",className="eyebrow"),
                     html.H1("COVID-19 Policy & Outcomes"),
                     html.P("Explore reported cases, deaths and government-response measures across countries.",
                            className="intro"),
                     html.Span(f"{info['date_start']} to {info['date_end']} | OxCGRT historical snapshot",className="date-badge")]),
        html.Section([metric_card("Country codes",str(info["country_codes"]),"Across the full dataset"),
                      metric_card("Country-day records",f"{info['rows']:,}","Before interactive filtering"),
                      metric_card("Reported values",html.Span(id="coverage"),"Selected indicator and date")],className="metrics"),
        html.Section([html.H2("Explore the snapshot"),
                      html.Div([html.Div([html.Label("Indicator",htmlFor="metric"),dcc.Dropdown(id="metric",options=[{"label":v,"value":k} for k,v in METRICS.items()],value="ConfirmedCases",clearable=False)]),
                                html.Div([html.Label("Snapshot date",htmlFor="date"),dcc.Dropdown(id="date",options=dates,value=dates[-1],clearable=False)]),
                                html.Div([html.Label("Geographical region",htmlFor="region"),dcc.Dropdown(id="region",options=["All regions",*sorted(frame.Region.unique())],value="All regions",clearable=False)]),
                                html.Div([html.Label("Compare countries",htmlFor="countries"),dcc.Dropdown(id="countries",options=countries,value=defaults,multi=True)])],className="filters"),
                      html.P("Missing reports remain missing. Cumulative counts may contain revisions; policy scores are ordinal.",className="muted")],className="panel"),
        html.Div([html.Section(dcc.Graph(id="map",config={"displaylogo":False,"topojsonURL":"/assets/topojson/"}),className="panel"),
                  html.Section(dcc.Graph(id="trend",config={"displaylogo":False}),className="panel")],className="charts"),
        html.Section([html.H2("Reporting completeness"), html.P("The denominator is every country code observed in the selected region during the snapshot. Missing reports and absent rows are shown separately.",className="muted"), dcc.Graph(id="reporting",config={"displaylogo":False})],className="panel coverage-panel"),
        html.Section([html.H2("Country-level observations"),
                      dash_table.DataTable(id="observations",columns=[{"name":"Country","id":"CountryName"},{"name":"Region","id":"Region"},{"name":"Reported value","id":"Value"}],page_size=10,sort_action="native",
                          style_table={"overflowX":"auto"},style_header={"backgroundColor":"#edf0f4","fontWeight":"bold"},
                          style_cell={"textAlign":"left","padding":"10px","fontFamily":"Arial","fontSize":13,"minWidth":"0","whiteSpace":"normal"},style_cell_conditional=[{"if":{"column_id":"CountryName"},"width":"42%"},{"if":{"column_id":"Region"},"width":"32%"},{"if":{"column_id":"Value"},"width":"26%","textAlign":"right"}])],className="panel"),
        html.Footer("Historical reported data only. Observational comparisons do not establish policy effectiveness. Missing and ambiguous regions are not silently reassigned.")
    ])
    @app.callback(Output("map","figure"),Output("trend","figure"),Output("observations","data"),Output("coverage","children"),Output("reporting","figure"),
                  Input("metric","value"),Input("date","value"),Input("region","value"),Input("countries","value"))
    def update(metric,date,region,countries):
        a,b,rows,total,reported=figures(frame,metric,date,region,countries)
        return a,b,rows,f"{reported}/{total}",coverage_figure(frame,metric,region,date)
    return app


if __name__=="__main__":
    create_app().run(host="127.0.0.1",port=8050,debug=False)
