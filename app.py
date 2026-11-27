import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import networkx as nx
from demo import run,graph
st.set_page_config(page_title='CourierOpt',layout='wide')
st.title('CourierOpt | Smart delivery planner')
size=st.sidebar.selectbox('Parcel dataset',[12,100,500]); capacity=st.sidebar.slider('Vehicle capacity (kg)',0,200,25)
a,c,dp,d,(order,walk,km),times=run(size,capacity)
x,y,z=st.columns(3); x.metric('Selected parcels',len(c)); y.metric('Loaded weight',f"{sum(p['weight'] for p in c)} / {capacity} kg"); z.metric('Route distance',f'{km} km')
t1,t2,t3,t4=st.tabs(['Prioritization','Packing','Route','Performance'])
with t1: st.dataframe(pd.DataFrame(a),use_container_width=True)
with t2:
    st.write('Optimal delivery value:',dp[-1][-1]); st.dataframe(pd.DataFrame(c)); st.write('DP table (rows: parcels, columns: capacity)'); st.dataframe(pd.DataFrame(dp))
with t3:
    st.write('Delivery order: '+' → '.join(order)); st.write('Actual road walk: '+' → '.join(walk)); st.write('Shortest distances from depot:',d)
    g=nx.Graph(graph()); pos=nx.spring_layout(g,seed=42); fig,ax=plt.subplots(); nx.draw(g,pos,with_labels=True,ax=ax,node_color='lightblue'); nx.draw_networkx_edge_labels(g,pos,edge_labels=nx.get_edge_attributes(g,'weight'),ax=ax); nx.draw_networkx_edges(g,pos,edgelist=list(zip(walk,walk[1:])),edge_color='red',width=3,ax=ax); st.pyplot(fig); plt.close(fig)
with t4: st.caption('Median of five runs; route timing includes shortest-path preprocessing.'); st.bar_chart(pd.DataFrame({'Milliseconds':times})); st.dataframe(pd.DataFrame({'Milliseconds':times}))
