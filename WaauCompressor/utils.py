import os
import gzip
import shutil
import logging
from PIL import Image
import PyPDF2
from app import app

logger = logging.getLogger(__name__)

ALLOWED_EXTENSIONS = {
    'pdf': ['pdf'],
    'image': ['jpg', 'jpeg', 'png', 'gif'],
    'text': ['txt', 'md', 'csv', 'log']
}

def is_allowed_file(filename):
    """Check if file extension is allowed"""
    if '.' not in filename:
        return False
    
    ext = filename.rsplit('.', 1)[1].lower()
    for file_type, extensions in ALLOWED_EXTENSIONS.items():
        if ext in extensions:
            return True
    return False

def get_file_size(filepath):
    """Get file size in KB"""
    return os.path.getsize(filepath) / 1024

def get_file_type(filename):
    """Determine file type based on extension"""
    if '.' not in filename:
        return None
    
    ext = filename.rsplit('.', 1)[1].lower()
    for file_type, extensions in ALLOWED_EXTENSIONS.items():
        if ext in extensions:
            return file_type
    return None

def compress_file(filepath):
    """Compress file based on its type"""
    filename = os.path.basename(filepath)
    file_type = get_file_type(filename)
    
    try:
        if file_type == 'image':
            return compress_image(filepath)
        elif file_type == 'pdf':
            return compress_pdf(filepath)
        elif file_type == 'text':
            return compress_text(filepath)
        else:
            logger.error(f"Unsupported file type: {file_type}")
            return None
    except Exception as e:
        logger.error(f"Error compressing file {filename}: {str(e)}")
        return None

def compress_image(filepath):
    """Compress image file using Pillow"""
    try:
        filename = os.path.basename(filepath)
        name, ext = os.path.splitext(filename)
        compressed_filename = f"{name}_compressed{ext}"
        compressed_path = os.path.join(app.config['COMPRESSED_FOLDER'], compressed_filename)
        
        with Image.open(filepath) as img:
            # Convert to RGB if necessary
            if img.mode in ('RGBA', 'LA', 'P'):
                img = img.convert('RGB')
            
            # Compress with reduced quality
            img.save(compressed_path, optimize=True, quality=70)
        
        return compressed_path
    except Exception as e:
        logger.error(f"Error compressing image: {str(e)}")
        return None

def compress_pdf(filepath):
    """Compress PDF file using PyPDF2"""
    try:
        filename = os.path.basename(filepath)
        name, ext = os.path.splitext(filename)
        compressed_filename = f"{name}_compressed{ext}"
        compressed_path = os.path.join(app.config['COMPRESSED_FOLDER'], compressed_filename)
        
        with open(filepath, 'rb') as input_file:
            reader = PyPDF2.PdfReader(input_file)
            writer = PyPDF2.PdfWriter()
            
            for page in reader.pages:
                # Compress page content
                page.compress_content_streams()
                writer.add_page(page)
            
            with open(compressed_path, 'wb') as output_file:
                writer.write(output_file)
        
        return compressed_path
    except Exception as e:
        logger.error(f"Error compressing PDF: {str(e)}")
        return None

def compress_text(filepath):
    """Compress text file using gzip"""
    try:
        filename = os.path.basename(filepath)
        name, ext = os.path.splitext(filename)
        compressed_filename = f"{name}_compressed.gz"
        compressed_path = os.path.join(app.config['COMPRESSED_FOLDER'], compressed_filename)
        
        with open(filepath, 'rb') as f_in:
            with gzip.open(compressed_path, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        
        return compressed_path
    except Exception as e:
        logger.error(f"Error compressing text file: {str(e)}")
        return None

def decompress_file(filepath):
    """Decompress file based on its type"""
    filename = os.path.basename(filepath)
    
    try:
        if filename.endswith('.gz'):
            return decompress_text(filepath)
        else:
            # For images and PDFs, decompression is not typically needed
            # as they are already in their original format
            logger.info(f"File {filename} doesn't need decompression")
            return filepath
    except Exception as e:
        logger.error(f"Error decompressing file {filename}: {str(e)}")
        return None

def decompress_text(filepath):
    """Decompress gzip text file"""
    try:
        filename = os.path.basename(filepath)
        if filename.endswith('.gz'):
            decompressed_filename = filename[:-3]  # Remove .gz extension
        else:
            decompressed_filename = f"{filename}_decompressed"
        
        decompressed_path = os.path.join(app.config['COMPRESSED_FOLDER'], decompressed_filename)
        
        with gzip.open(filepath, 'rb') as f_in:
            with open(decompressed_path, 'wb') as f_out:
                shutil.copyfileobj(f_in, f_out)
        
        return decompressed_path
    except Exception as e:
        logger.error(f"Error decompressing text file: {str(e)}")
        return None
