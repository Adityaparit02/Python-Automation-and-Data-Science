
import torch

from transformers import AutoTokenizer
from transformers import AutoModelForCausalLM

# Load pretrained model
model_name = "distilgpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

# Input prompt
prompt = "Python is a very"

# Convert text into token IDs
inputs = tokenizer(prompt, return_tensors="pt")

# Enable evaluation mode
model.eval()

# Perform inference without gradient calculation
with torch.no_grad():
    outputs = model(**inputs)

# Extract logits for the final input position
logits = outputs.logits[0, -1, :]

# Convert logits into probabilities
probabilities = torch.softmax(logits, dim=-1)

# Select five highest probability tokens
values, indices = torch.topk(probabilities, 50)

print("Input:", prompt)
print("\nTop 50 predicted next tokens:")

for value, index in zip(values, indices):
    token = tokenizer.decode([index.item()])
    print(repr(token), round(value.item(), 4))
