from flask import Flask, render_template, request, jsonify
from mbart_translation import translate_text, get_languages
import time

app = Flask(__name__)

@app.route("/")
def index():
    languages = get_languages()
    # Set default languages for convenience
    default_source = "English"
    default_target = "Spanish"
    return render_template("index.html", languages=languages, 
                          default_source=default_source, default_target=default_target)

@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.json
        input_text = data.get("text", "").strip()
        source_lang = data.get("source")
        target_lang = data.get("target")
        
        # Validation
        if not input_text:
            return jsonify({"error": "Please enter text to translate"}), 400
        
        if source_lang == target_lang:
            return jsonify({"translation": input_text, "note": "Source and target languages are the same"}), 200
        
        # Perform translation
        start_time = time.time()
        translated = translate_text(input_text, source_lang, target_lang)
        processing_time = round(time.time() - start_time, 2)
        
        return jsonify({
            "translation": translated, 
            "processingTime": processing_time,
            "sourceLang": source_lang,
            "targetLang": target_lang
        })
    
    except Exception as e:
        app.logger.error(f"Translation error: {str(e)}")
        return jsonify({"error": "Translation failed. Please try again."}), 500

@app.route("/languages")
def languages():
    return jsonify({"languages": get_languages()})

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=5000, debug=False)