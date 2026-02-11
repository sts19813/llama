from llama_cpp import Llama

# ------------------------------
# CARGAR MODELO GGUF EN GPU
# ------------------------------
MODEL_PATH = "Wizard-Vicuna-7B-Uncensored.Q2_K.gguf"
print("Cargando modelo GGUF en GPU...")

# n_gpu_layers define cuántas capas del modelo se cargan en GPU
# Ajusta según la VRAM de tu GPU (por ejemplo, 28 capas para 8GB, 32+ para 12GB+)
llm = Llama(
    model_path=MODEL_PATH,
    n_gpu_layers=32,  # número de capas en GPU
    n_threads=8,      # número de threads CPU
    verbose=True,
)

print("Modelo cargado en GPU. ¡Listo para chatear!\n")

# ------------------------------
# LOOP DE CHAT
# ------------------------------
while True:
    user_input = input("Tú: ")
    
    if user_input.lower() in ["salir", "exit", "adiós"]:
        print("Bot: Hasta luego 👋")
        break
    
    if user_input.strip() == "":
        continue

    # Generar respuesta
    response = llm(user_input, max_tokens=200)
    bot_text = response['choices'][0]['text']
    
    print(f"Bot: {bot_text}\n")
