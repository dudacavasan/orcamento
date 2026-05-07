import streamlit as st
st.title('Calculadora de orçamento para PC')

orcamento_total = st.number_input('Orçamento total: ', min_value = 0, value = 5000)

processador = st.number_input('Processador', min_value = 0,value = 0)
placa_de_video = st.number_input('Placa de video', min_value = 0,value = 0)
ram = st.number_input('Memória RAM', min_value = 0,value = 0)
placa_mae = st.number_input('Placa-mãe', min_value = 0,value = 0)
armazenamento = st.number_input('SSD/HD', min_value = 0,value = 0)
fonte = st.number_input('Fonte',  min_value = 0,value = 0)
gabinete = st.number_input('Gabinete', min_value = 0,value = 0)
cooler = st.number_input('Cooler', min_value = 0,value = 0)
monitor = st.number_input('Monitor', min_value = 0, value = 0)
teclado_e_mouse = st.number_input('Teclado e Mouse', min_value = 0, value = 0)
sistema_operacional = st.number_input('Sistema Operacional', min_value = 0, value = 0)
outros = st.number_input('Outros Periféricos', min_value = 0, value = 0)


if st.button('Calcular Orçamento'):
    total_pecas = processador + placa_de_video + ram + placa_mae + armazenamento + fonte + gabinete + cooler + monitor + teclado_e_mouse + sistema_operacional + outros
    sobra = orcamento_total - total_pecas

    if total_pecas > orcamento_total:
        st.error(f'Orçamento estourado, você passou: R$ {sobra}')
    else:
        st.success(f'Orçamento ok, sobra: R$ {sobra}')