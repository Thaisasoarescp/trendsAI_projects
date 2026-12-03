#Bibliotecas
import os
import openai


#Conexão com o LLM e configuração da conexão
client = openai.OpenAI(
    base_url=os.getenv("LINK"),
    api_key="anything",
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)


#Variáveis de ambiente
MODEL = os.getenv("MODELO")
system = os.getenv("SYSTEM_PROMPT")

#Variáveis para auxiliar na chamada dentro do assunto do agente
palavras_chave = ["violência", "violencia", "abuso", "agressão", "agressao", "ameaça", "ameaca", "assédio", "assedio", "estupro", "perseguição", "perseguicao", "agredida", "agredido", "espancamento", 
                  "violência doméstica", "violencia domestica", "violência", "psicológica", "psicologica", "perigo", "medo", "sexo", "sexual", "bater", "enforcar", "estrangular", "tapa", "soco", "chute", "chutar", "ferimento", "hematoma", "lesão", "queimar", 
                  "humilha", "manipula", "xinga", "controla", "intimida"]


#Função de comunicação com o LLM
def answer(question, history):


    
    mensagem = question.lower()

    #Tratamento de erros iniciais
    if not question:
        return "Erro: Mensagem vazia. Por favor, digite uma mensagem"
    elif not any(palavra in mensagem for palavra in palavras_chave):
        return "Sua mensagem está fora dos parâmetros de análise, o ELAS INDEPENDENTE é um agente de orientação de mulheres em situação de vulnerabilidade"

    
    #Preparação da solicitação ao LLM juntando a pergunta e o prompt guia do agente
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": question}],)

        #Retorno de ausência de resposta
        if not response.choices:
            return "Erro: o modelo não conseguiu retornar respostas"
        
        #Retorno de resposta vazia
        answer = response.choices[0].message.content
        if not answer or not answer.strip():
            return "Erro: o modelo retornou uma resposta vazia."

        
    #Tratanmento de erros já disponibilizados pela biblioteca openai
    except openai.AuthenticationError:
        return "Erro de autenticação: verifique as credenciais de acesso ao modelo."

    except openai.PermissionDeniedError:
        return "Erro de permissão: sua aplicação não possui autorização para acessar o modelo."
    
    except openai.APITimeoutError:
        return "Tempo limite excedido: o modelo demorou muito para responder."

    except openai.APIConnectionError:
        return "Não foi possível estabelecer conexão com o servidor do modelo."

    except openai.RateLimitError:
        return "Limite de requisições excedido. Tente novamente mais tarde."

    except openai.InternalServerError:
        return "O serviço do modelo está temporariamente indisponível."

    except openai.APIStatusError as error:
        return f"Erro retornado pelo servidor: HTTP {error.status_code}."

    except Exception as error:
        print(f"Erro inesperado: {error}")
        return "Ocorreu um erro inesperado ao processar sua solicitação."

    return response.choices[0].message.content

