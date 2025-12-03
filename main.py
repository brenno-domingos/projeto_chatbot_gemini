# main.py

# Importamos nossa nova camada de serviço
from services import ai_service
from google.api_core import exceptions as google_exceptions

if __name__ == "__main__":
    
    # 1. Configuração (Chama o serviço)
    if not ai_service.configurar_cliente():
        print("Erro crítico: Falha na configuração da API Key.")
        exit()
        
    # 2. Entrada do Usuário
    meu_prompt = "Explique o que é arquitetura em camadas de software em 1 parágrafo curto."
    
    # 3. Execução e Tratamento de Erros (A camada visual lida com o feedback)
    try:
        print("\nSolicitando resposta ao Serviço de IA...")
        
        # Chama a função que agora mora na pasta services
        resposta_texto = ai_service.get_resposta_gemini(meu_prompt)
        
        print("\n--- RESPOSTA ---")
        print(resposta_texto)
        print("----------------")

    # Tratamento de Erros (Mantivemos aqui para dar feedback visual ao usuário)
    except (google_exceptions.ServiceUnavailable, google_exceptions.DeadlineExceeded):
        print("\n[ERRO DE CONEXÃO]")
        print("A internet caiu ou o Google está fora do ar.")

    except (google_exceptions.InvalidArgument, google_exceptions.PermissionDenied, google_exceptions.ResourceExhausted) as e:
        print(f"\n[ERRO DE API] Ocorreu um erro na requisição: {e}")
        
    except Exception as e:
        print(f"\n[ERRO DESCONHECIDO] {e}")