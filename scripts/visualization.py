import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as ps
import seaborn as sns
from statsmodels.graphics.gofplots import qqplot
colors = plt.cm.Paired.colors[:15]
def create_bar_plot(df,txt):
    '''
    creates a bar plot of the requested data
    '''
    plt.clf()
    fig,ax=plt.subplots(1)
    plt.bar(x=df.index,data=df,height=df,color=colors)
    plt.xticks(rotation=45,ha='right')
    plt.title(txt,weight="bold")
    return fig
def create_pie_plot(df,txt):
    '''
    creates a pie plot of the requested data
    '''
    plt.clf()
    fig,ax=plt.subplots(figsize=(8,5))
    plt.pie(x=df,labels=df.index,
            colors=colors,startangle=150,radius=1.5,center=(1.5,2.1),
            counterclock=False,
            wedgeprops=dict(width=1.1,edgecolor="w",)
            ,autopct='%0.1f%%',textprops={'ha':'right','size':6})
    plt.title(txt, weight='bold')
    centre_circle = plt.Circle((1.3, 2.1), 1.1, fc='white', linewidth=1.25)
    fig = plt.gcf()
    fig.gca().add_artist(centre_circle)
    plt.axis('equal')  # Ensure the pie is drawn as a circle

    plt.tight_layout()
    return fig

def create_line_plot(df):
    return
def create_pie_pd(df,txt):
    plt.clf()
    df.plot.pie(wedgeprops=dict(width=0.8,edgecolor='w'),color=colors,autopct="%1.1f%%",
                                        startangle=120
                                        )
    center_circle2=plt.Circle((-.1,-.1),.75,color='w',linewidth=1.2)
    fig=plt.gcf()
    fig.gca().add_artist(center_circle2)
    plt.axis('equal')
    plt.ylabel("count",rotation=90)
    plt.title(txt)
    plt.tight_layout()
    return fig
def create_barh_plot(df,txt="title of the plot"):
    plt.clf()
    fig,ax=plt.subplots(figsize=(10,5))
    df.plot.barh(color=colors)
    plt.title(txt,weight='bold')
    plt.tight_layout()
    plt.yticks(fontsize=8)
    #fig=plt.gcf()
    return fig

def create_bar_plot_dic(dc,txt="title of the graph"):
    plt.clf()
    fig,ax=plt.subplots(figsize=(8,5))
    plt.bar(dc.keys(),dc.values(),color=colors)
    plt.title(txt, weight="bold")
    plt.xticks(rotation=60,ha='right')
    return fig

def create_barh_plot_dic(dc,txt="title of the graph"):
    plt.clf()
    fig,ax=plt.subplots(figsize=(8,5))
    plt.barh(dc.keys(),width=dc.values(),color=colors)
    plt.title(txt, weight="bold")
    #plt.xticks(rotation=60,ha='right')
    return fig