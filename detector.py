from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch

# Load lightweight model for testing (sentiment-based proxy)
model_name = "distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

def detect_fake_news(text):
    max_length = 512

    # Tokenize without truncation
    tokens = tokenizer.encode(text, truncation=False)

    # Split tokens into chunks of <= max_length
    chunks = [tokens[i:i + max_length] for i in range(0, len(tokens), max_length)]

    predictions = []
    for chunk in chunks:
        inputs = torch.tensor([chunk])  # Convert chunk to tensor
        with torch.no_grad():  # Disable gradient calculation (faster inference)
            outputs = model(inputs)
        pred = torch.argmax(outputs.logits, dim=1).item()
        predictions.append(pred)

    # Majority vote: If most chunks predicted as fake (negative sentiment), mark as fake
    return 1 if predictions.count(0) > predictions.count(1) else 0  # 1 = Fake, 0 = Real
