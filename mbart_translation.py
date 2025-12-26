# translation.py
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

model_name = "facebook/mbart-large-50-many-to-many-mmt"
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

print("Loading tokenizer...")
tokenizer = MBart50TokenizerFast.from_pretrained("facebook/mbart-large-50-many-to-many-mmt")
print("Tokenizer loaded!")

print("Loading model...")
model = MBartForConditionalGeneration.from_pretrained("facebook/mbart-large-50-many-to-many-mmt")
print("Model loaded!")

def translate(text, src_lang, tgt_lang):
    tokenizer.src_lang = src_lang
    encoded = tokenizer(text, return_tensors="pt")
    generated_tokens = model.generate(**encoded, forced_bos_token_id=tokenizer.lang_code_to_id[tgt_lang])
    return tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)[0]
# mbart_translation.py
from transformers import MBartForConditionalGeneration, MBart50TokenizerFast

model = MBartForConditionalGeneration.from_pretrained("facebook/mbart-large-50-many-to-many-mmt")
tokenizer = MBart50TokenizerFast.from_pretrained("facebook/mbart-large-50-many-to-many-mmt")

language_codes = {
    "English": "en_XX", "Telugu": "te_IN", "Hindi": "hi_IN", "French": "fr_XX", "German": "de_DE",
    "Spanish": "es_XX", "Tamil": "ta_IN", "Gujarati": "gu_IN", "Chinese": "zh_CN"
    # Add more as needed
}

def translate_text(text, source_lang_name, target_lang_name):
    source_lang = language_codes[source_lang_name]
    target_lang = language_codes[target_lang_name]

    tokenizer.src_lang = source_lang
    encoded = tokenizer(text, return_tensors="pt")
    generated = model.generate(**encoded, forced_bos_token_id=tokenizer.lang_code_to_id[target_lang])
    return tokenizer.batch_decode(generated, skip_special_tokens=True)[0]

def get_languages():
    return list(language_codes.keys())
