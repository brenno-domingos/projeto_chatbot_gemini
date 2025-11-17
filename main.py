# main.py

import os
import google.generativeai as genai
from dotenv import load_dotenv
import config # <--- ADIÇÃO DA FASE 2

# M-05: Carrega variáveis de ambiente do arquivo .env (da Fase 1)
load_dotenv()

# --- FUNÇÃO DA FASE 1 ---
def configurar_cliente():
    """
    Configura o cliente da API Google AI.
    Retorna True se bem-sucedido, False caso contrário.
    """
    try:
        # M-04: Autenticação Segura (lendo da variável de ambiente)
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

# --- FUNÇÃO ADICIONADA NA FASE 2 ---
def gerar_conteudo(prompt_usuario):
    """
    Envia um prompt para o modelo Gemini e retorna o texto da resposta.
    
    (Cobre M-06: Geração e M-03: Processamento da Resposta)
    """
    
    # M-09: Configuração do Modelo
    model = genai.GenerativeModel(
        model_name=config.MODEL_NAME,
        generation_config=config.GENERATION_CONFIG
        # O SDK cuida do M-01 (HTTPS) e M-02 (JSON)
    )
    
    print(f"\nEnviando prompt (modelo: {config.MODEL_NAME})...")
    
    # M-06: Envia o prompt para a API
    response = model.generate_content(prompt_usuario)
    
    # M-03: Extrai o texto limpo da resposta
    texto_resposta = response.text
    return texto_resposta

# --- BLOCO PRINCIPAL ATUALIZADO NA FASE 2 ---
# (Substitui o if __name__ == "__main__" antigo)
if __name__ == "__main__":
    if not configurar_cliente():
        exit()
        
    meu_prompt = "Qual o melhor time do rio grande do sul"
    
    resposta_ia = gerar_conteudo(meu_prompt)
    
    print("\n--- RESPOSTA DA IA ---")
    print(resposta_ia)
    print("----------------------")