from langchain_ollama import OllamaLLM
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_google_community import GmailToolKit
from langchain_community.gmail.utils import build_gmail_service # type: ignore
from langchain_community.gmail._utils import get_google_credentials # type: ignore

def main():
    #inicializa el modelo
    llm = OllamaLLM(model="gpt-oss:20b-cloud")

    #inicializar el tool
    search_tool = DuckDuckGoSearchRun()

    try: 
        credentials = get_google_credentials(scopes=["https://www.googleapis.com/auth/gmail.send"])
        api_resource = build_gmail_service(credentials)
        toolkit = GmailToolKit(api_resource=api_resource)
        gmail_tools= toolkit.get_tools()
        send_tools = next(tool for tool in gmail_tools if "send" in "send" in tool.name.lower())
        email_enable = True
        email_destino = input('Ingresa tu correo electronico: ')
    except Exception as e:
         print((f"No se pudo configurar Gmail: {repr(e)}. El envío de correos esta deshabilitado" ))
         email_enable = False 


    while True:
        pregunta = input('>> ')
        if pregunta.lower() in ['salir']:
            break

    #busqueda web
    search_query = pregunta
    search_results = search_tool.run(search_query)

    #usa el llm para brindar un rresumen sobre la busqueda
    prompt_resumen =f"resume la siguiente busqueda de {search_results}:\n\n{search_results}"
    resumen = llm.invoke(prompt_resumen)
    print(resumen)

    if email_enable:
        send_tools.run({
            "to":email_destino,
            "subject": f"Resumen de busqueda:{search_query}",
            "message": str(resumen)
        })
        print("Resumen enviado por correo. ")
    else:
        print("Envío de correo deshabilitado")

if __name__ == "__main__":
    main()
