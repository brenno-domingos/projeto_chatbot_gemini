# main.py
import os
import google.generativeai as genai
from dotenv import load_dotenv
import config # (da Fase 2)

# --- ADIÇÃO DA FASE 3 ---
# A biblioteca do Google pode levantar vários erros
from google.api_core import exceptions as google_exceptions

# --- FUNÇÃO DA FASE 1 ---
def configurar_cliente():
    """
    Configura o cliente da API Google AI (M-04, M-05).
    Retorna True se bem-sucedido, False caso contrário.
    """
    try:
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        
        if not api_key:
            print("Erro: Chave de API 'GOOGLE_API_KEY' não encontrada.")
            print("Verifique seu arquivo .env.")
            return False
            
        genai.configure(api_key=api_key)
        print("Cliente da API configurado com sucesso.")
        return True
        
    except Exception as e:
        print(f"Erro ao configurar o cliente da API: {e}")
        return False

# --- FUNÇÃO DA FASE 2 ---
def gerar_conteudo(prompt_usuario):
    """
    Envia um prompt para o modelo Gemini e retorna o texto da resposta.
    (Cobre M-06: Geração e M-03: Processamento da Resposta)
    """
    model = genai.GenerativeModel(
        model_name=config.MODEL_NAME,
        generation_config=config.GENERATION_CONFIG
    )
    
    print(f"\nEnviando prompt (modelo: {config.MODEL_NAME})...")
    
    response = model.generate_content(prompt_usuario)
    
    texto_resposta = response.text
    return texto_resposta

# --- BLOCO PRINCIPAL ATUALIZADO NA FASE 3 ---
if __name__ == "__main__":
    
    # Fase 1: Configuração
    if not configurar_cliente():
        exit()
        
    meu_prompt = "Qual a origem do nome Edyo"
    
    # --- INÍCIO DA ADIÇÃO DA FASE 3 ---
    try:
        # Tenta executar o código da Fase 2
        resposta_ia = gerar_conteudo(meu_prompt)
        print("\n--- RESPOSTA DA IA ---")
        print(resposta_ia)
        print("----------------------")

    # M-07: Erros de Conexão (Timeout, DNS, Rede)
    except (google_exceptions.ServiceUnavailable, google_exceptions.DeadlineExceeded) as e:
        print("\n[ERRO DE ROBUSTEZ (M-07)]")
        print("Não foi possível conectar ao servidor do Google (Timeout ou Rede).")
        print(f"Detalhes: {e}")

    # M-08: Erros da API (4xx - Erro do Cliente)
    # Ex: Quota (429), Chave Inválida (403), Argumento Inválido (400)
    except (google_exceptions.InvalidArgument, google_exceptions.PermissionDenied, google_exceptions.ResourceExhausted) as e:
        print("\n[ERRO DA API (M-08 - 4xx)]")
        print("A requisição falhou. Verifique sua chave, quota ou o prompt enviado.")
        print(f"Detalhes: {e}")
        
    # M-08: Erros da API (5xx - Erro do Servidor)
    except google_exceptions.InternalServerError as e:
        print("\n[ERRO DA API (M-08 - 5xx)]")
        print("O Google AI teve um erro interno no servidor.")
        print(f"Detalhes: {e}")

    # Captura genérica para outros erros
    except Exception as e:
        print(f"\n[ERRO INESPERADO]")
        print(f"Ocorreu um erro não identificado: {type(e).__name__} - {e}")
    # --- FIM DA ADIÇÃO DA FASE 3 ---