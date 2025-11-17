# config.py

# M-09: Configuração Mínima
MODEL_NAME = "gemini-2.5-flash" 
TEMPERATURE = 0.7
MAX_OUTPUT_TOKENS = 24000

GENERATION_CONFIG = {
    "temperature": TEMPERATURE,
    "max_output_tokens": MAX_OUTPUT_TOKENS,
}