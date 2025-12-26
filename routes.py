from flask import request, jsonify, render_template
from models import get_languages, get_supported_pairs, translate_text

def register_routes(app):
    @app.route('/')
    def index():
        """Render the main page"""
        languages = get_languages()
        return render_template('index.html', languages=languages)
    
    @app.route('/translate', methods=['POST'])
    def translate():
        """API endpoint for translation - accepts both JSON and form data"""
        print("Headers:", request.headers)
        print("Form data:", request.form)
        print("JSON data:", request.json)
        
        # Try to get JSON data first
        json_data = request.get_json(silent=True)
        
        # If not JSON, try to get form data
        if json_data:
            text = json_data.get('text', '')
            source_lang = json_data.get('source_lang', '')
            target_lang = json_data.get('target_lang', '')
        else:
            # Get form data
            text = request.form.get('text', '')
            source_lang = request.form.get('source_lang', '')
            target_lang = request.form.get('target_lang', '')
        
        # Debug output
        print(f"Text: '{text}'")
        print(f"Source: '{source_lang}'")
        print(f"Target: '{target_lang}'")
        
        # Check if all required fields are present
        if not all([text, source_lang, target_lang]):
            missing = []
            if not text: missing.append('text')
            if not source_lang: missing.append('source_lang')
            if not target_lang: missing.append('target_lang')
            return jsonify({'error': f'Missing required fields: {", ".join(missing)}'}), 400
        
        # Validate input
        if not text.strip():
            return jsonify({'error': 'Text cannot be empty'}), 400
        
        # Translate
        try:
            translated_text = translate_text(text, source_lang, target_lang)
            return jsonify({'translated_text': translated_text})
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    @app.route('/languages')
    def languages():
        """API endpoint to get available languages"""
        return jsonify({'languages': get_languages()})
    
    @app.route('/supported_pairs')
    def supported_pairs():
        """API endpoint to get supported language pairs"""
        return jsonify({'supported_pairs': get_supported_pairs()})