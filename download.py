from mlx_lm import load

# This will download the model to your Hugging Face cache
# and verify it's ready for use.
model_id = "mlx-community/Llama-3.2-3B-Instruct-4bit"
print(f"🚀 Starting download for {model_id}...")

model, tokenizer = load(model_id)

print("✅ Model downloaded and loaded successfully!")
