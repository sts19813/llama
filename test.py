import llama_cpp
print("llama_cpp instalado correctamente")

# ruta al archivo GGUF
model_path = "/models/Wizard-Vicuna-7B-Uncensored.Q2_K.gguf"

# cargar el modelo (CPU)
llm = Llama(model_path=model_path, n_threads=8)

# generar texto
prompt = "Hello, can you introduce yourself?"
output = llm(prompt, max_tokens=200, temperature=0.7)
print(output["choices"][0]["text"])
