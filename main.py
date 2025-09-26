import streamlit as st
import pandas as pd

st.set_page_config(page_title="My eggs", page_icon="🐣")

st.markdown(""" 
# Boas vindas!

## Nosso APP Financeiro!

Espero que você curta a experiência da nossa solução para organização financeira! 

""")

#Widget de upload de dados
file_upload = st.file_uploader(label="Faça upload do dados aqui", type=['csv'])

# Verifica se algum arquivo foi feito upload
if file_upload: 
   
   # Leitura dos dados
   df = pd.read_csv(file_upload)
   df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y").dt.date 
  
   # Exibição dos dados no App
   
         #A De forma simples ---> st.dataframe(df)
    
   #B Exibição dos dados no App "formatando"
   exp1 = st.expander("Dados Brutos")
   columns_fmt = {"Valor":st.column_config.NumberColumn("Valor", format="R$ %f")}
   exp1.dataframe(df, hide_index=True, column_config=columns_fmt)

   # Visão Instituições Financeiras
   exp2= st.expander("Instituições")
   df_instituicao = df.pivot_table(index="Data", columns="Instituicao", values="Valor")

   # Abas para diferentes visualizações
   tab_data, tab_history, tab_share = exp2.tabs(["Dados", "Histórico","Distribuição"])
   
   # Exibe Dataframe
   with tab_data:
      st.dataframe(df_instituicao)

   # Exibe Histórico
   with tab_history:
      st.line_chart(df_instituicao)

   # Exibe Distribuição
   with tab_share:

      #1 inicio da opção 1 ----------------------------------------------------

      #1 Cria um calendario e caso a pessoa escolha uma data que não existe,
      #1 mostra a mensagem "Data não existe!"
      
      #1 date = st.date_input("Data para Distribuição",
      #1                     min_value=df_instituicao.index.min(),
      #1                     max_value=df_instituicao.index.max())
      #1
      #1 if date not in df_instituicao.index:
      #1   st.warning("Data não existe! Informe uma data válida")

      #1 else:
      #1   st.bar_chart(df_instituicao.loc[date])
       
      #1 Fim da opção 1 -------------------------------------------------------
      
      #2 inicio da opção 2 ============================================================    

      #2 Se deixar somente essa linha e comentar as "#1" obtem a última data dos dados
      #2 last_dt = df_instituicao.sort_index().iloc[-1]
      #2 st.bar_chart(last_dt)
      
      #2 Fim da opção 2 ===============================================================
      
      #3 mostra somente as datas validas em uma caixa de opções.

      # Filtro de data
      date = st.selectbox("Filtro Data", options=df_instituicao.index)

      # Grafico de Distribuição 
      st.bar_chart(df_instituicao.loc[date])

      #Sem Dados...  