import os
import logging
from flask import render_template, request, redirect, url_for, flash, send_file, jsonify
from werkzeug.utils import secure_filename
from app import app
from utils import compress_file, decompress_file, get_file_size, is_allowed_file

logger = logging.getLogger(__name__)

@app.route('/')
def home():
    """Home page with application information and WAUU branding"""
    return render_template('home.html')

@app.route('/compressor')
def compressor():
    """Compressor page with file upload and processing interface"""
    return render_template('compressor.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    """Handle file upload and compression"""
    if 'file' not in request.files:
        flash('No file selected', 'error')
        return redirect(url_for('compressor'))
    
    file = request.files['file']
    operation = request.form.get('operation', 'compress')
    
    if file.filename == '':
        flash('No file selected', 'error')
        return redirect(url_for('compressor'))
    
    if file and is_allowed_file(file.filename):
        try:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Get original file size
            original_size = get_file_size(filepath)
            
            # Process the file
            if operation == 'compress':
                processed_file = compress_file(filepath)
                if processed_file:
                    processed_size = get_file_size(processed_file)
                    compression_ratio = ((original_size - processed_size) / original_size) * 100
                    
                    flash(f'File compressed successfully! Original: {original_size:.2f} KB, Compressed: {processed_size:.2f} KB, Savings: {compression_ratio:.1f}%', 'success')
                    return send_file(processed_file, as_attachment=True)
                else:
                    flash('Error compressing file', 'error')
            else:  # decompress
                processed_file = decompress_file(filepath)
                if processed_file:
                    processed_size = get_file_size(processed_file)
                    flash(f'File decompressed successfully! Size: {processed_size:.2f} KB', 'success')
                    return send_file(processed_file, as_attachment=True)
                else:
                    flash('Error decompressing file', 'error')
            
            # Clean up uploaded file
            os.remove(filepath)
            
        except Exception as e:
            logger.error(f"Error processing file: {str(e)}")
            flash(f'Error processing file: {str(e)}', 'error')
    else:
        flash('Invalid file type. Please upload PDF, image (JPG, PNG, GIF), or text files.', 'error')
    
    return redirect(url_for('compressor'))

@app.errorhandler(413)
def too_large(e):
    """Handle file too large error"""
    flash('File is too large. Maximum size is 50MB.', 'error')
    return redirect(url_for('compressor'))
