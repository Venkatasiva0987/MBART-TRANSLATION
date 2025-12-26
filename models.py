from transformers import MarianMTModel, MarianTokenizer
import torch

# Dictionary mapping language pairs to model names
language_pairs = {
    ("English", "Spanish"): "Helsinki-NLP/opus-mt-en-es",
    ("Spanish", "English"): "Helsinki-NLP/opus-mt-es-en",
    ("English", "French"): "Helsinki-NLP/opus-mt-en-fr",
    ("French", "English"): "Helsinki-NLP/opus-mt-fr-en",
    ("English", "German"): "Helsinki-NLP/opus-mt-en-de",
    ("German", "English"): "Helsinki-NLP/opus-mt-de-en",
    ("English", "Russian"): "Helsinki-NLP/opus-mt-en-ru",
    ("Russian", "English"): "Helsinki-NLP/opus-mt-ru-en",
    ("English", "Chinese"): "Helsinki-NLP/opus-mt-en-zh",
    ("Chinese", "English"): "Helsinki-NLP/opus-mt-zh-en",
    ("English", "Italian"): "Helsinki-NLP/opus-mt-en-it",
    ("Italian", "English"): "Helsinki-NLP/opus-mt-it-en",
    ("English", "Portuguese"): "Helsinki-NLP/opus-mt-en-pt",
    ("Portuguese", "English"): "Helsinki-NLP/opus-mt-pt-en",
    ("English", "Arabic"): "Helsinki-NLP/opus-mt-en-ar",
    ("Arabic", "English"): "Helsinki-NLP/opus-mt-ar-en",
    ("English", "Telugu"): "Helsinki-NLP/opus-mt-en-te",
    ("Telugu", "English"): "Helsinki-NLP/opus-mt-te-en",
}

# Dictionary to store loaded models and tokenizers
loaded_models = {}

def get_languages():
    """Return a list of available languages"""
    languages = set()
    for pair in language_pairs.keys():
        languages.add(pair[0])
        languages.add(pair[1])
    return sorted(list(languages))

def get_supported_pairs():
    """Return a list of supported language pairs"""
    pairs = []
    for source, target in language_pairs.keys():
        pairs.append({"source": source, "target": target})
    return pairs

def load_model_for_pair(source_lang, target_lang):
    """Load and return the model and tokenizer for a given language pair"""
    pair = (source_lang, target_lang)
    
    # Return already loaded model if available
    if pair in loaded_models:
        return loaded_models[pair]
    
    # Check if we have a model for this language pair
    if pair not in language_pairs:
        raise ValueError(f"Translation from {source_lang} to {target_lang} is not supported")
    
    model_name = language_pairs[pair]
    
    # Load tokenizer and model
    print(f"Loading model for {source_lang} to {target_lang}...")
    tokenizer = MarianTokenizer.from_pretrained(model_name)
    model = MarianMTModel.from_pretrained(model_name)
    
    # Store in cache
    loaded_models[pair] = (model, tokenizer)
    return model, tokenizer

def translate_text(text, source_lang, target_lang):
    """Translate text from source language to target language"""
    try:
        # Handle the case when source and target are the same
        if source_lang == target_lang:
            return text
            
        # Load model and tokenizer
        model, tokenizer = load_model_for_pair(source_lang, target_lang)
        
        # Tokenize and translate
        inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)
        
        # Generate translation
        with torch.no_grad():
            translated = model.generate(**inputs)
            
        # Decode the translation
        result = tokenizer.batch_decode(translated, skip_special_tokens=True)[0]
        return result
        
    except ValueError as e:
        # Handle unsupported language pairs
        if "is not supported" in str(e):
            return f"Translation from {source_lang} to {target_lang} is not supported yet."
        raise
    except Exception as e:
        print(f"Translation error: {str(e)}")
        return f"Error translating text: {str(e)}"