from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# 1. Define the model name
model_name = "facebook/blenderbot-400M-distill"

# 2. Load the tokenizer and the model explicitly 
# (This bypasses the pipeline task-guessing issue entirely)
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

def generate_response(user_message: str) -> str:
    """Passes the user message to the NLP model and returns the response."""
    
    # Convert the text into numbers (tokens) the model can understand
    inputs = tokenizer(user_message, return_tensors="pt")
    
    # Generate the response tokens
    reply_ids = model.generate(**inputs)
    
    # Decode the response tokens back into readable text
    response = tokenizer.decode(reply_ids[0], skip_special_tokens=True)
    
    return response