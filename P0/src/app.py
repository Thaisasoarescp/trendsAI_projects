#Bibliotecas
import gradio as gr
from client import answer

#Criação e configuração da interface da interface e chamada da função answer

demo = gr.ChatInterface(
    fn=answer,
    title="ELAS INDEPENDENTES",
    description=(
        "Assistente de orientação informativa "
        "para mulheres em situação vulnerável."
        "Por gentileza, descreva detalhadamente a sua situação para que eu possa te orientar."
    ),
    chatbot=gr.Chatbot(show_label=False, buttons=[]
    ),).launch(server_name="0.0.0.0",
    server_port=8080,
    theme=gr.themes.Soft(),
    footer_links=[],
)

