# WAUU Compressor

## Overview

WAUU Compressor is a web-based file compression and decompression tool built for West African Union University. The application provides an intuitive interface for users to compress various file types including PDFs, images, and text files, with support for decompression of compressed files.

## System Architecture

The application follows a traditional web architecture pattern:

- **Frontend**: HTML templates with Bootstrap 5 for responsive UI, JavaScript for client-side interactions
- **Backend**: Flask web framework with Python
- **File Processing**: Server-side file handling with specialized compression algorithms for different file types
- **Storage**: Local file system for temporary file storage during processing

## Key Components

### Backend Components

1. **Flask Application (`app.py`)**
   - Main application configuration and setup
   - File upload limits (50MB max)
   - Directory management for uploads and compressed files
   - Session management with secret key configuration

2. **Route Handlers (`routes.py`)**
   - Home page rendering
   - Compressor interface
   - File upload and processing endpoint
   - RESTful API structure for file operations

3. **Utility Functions (`utils.py`)**
   - File type validation and detection
   - Compression algorithms for different file types (images, PDFs, text)
   - File size calculation and comparison
   - Support for multiple file formats: PDF, JPG, PNG, GIF, TXT, MD, CSV, LOG, GZ

### Frontend Components

1. **Template System**
   - Base template with Bootstrap integration
   - Home page with feature showcase
   - Compressor interface with file upload functionality
   - Responsive design with mobile support

2. **Static Assets**
   - Custom CSS with WAUU branding colors
   - JavaScript for file preview and form validation
   - Bootstrap 5 and Font Awesome integration

## Data Flow

1. **File Upload Process**
   - User selects file through web interface
   - Client-side validation checks file type and size
   - File is uploaded to server via POST request
   - Server validates file and stores in upload directory

2. **Compression Process**
   - File type is determined based on extension
   - Appropriate compression algorithm is applied
   - Original and compressed file sizes are calculated
   - Compression ratio is displayed to user

3. **File Management**
   - Uploaded files stored in `/uploads` directory
   - Compressed files stored in `/compressed` directory
   - Temporary file cleanup handled by the system

## External Dependencies

### Python Libraries
- **Flask**: Web framework for handling HTTP requests and responses
- **Werkzeug**: WSGI utilities and secure filename handling
- **PIL (Pillow)**: Image processing and compression
- **PyPDF2**: PDF file manipulation and compression
- **gzip**: Text file compression using standard gzip algorithm

### Frontend Libraries
- **Bootstrap 5**: Responsive UI framework
- **Font Awesome**: Icon library for enhanced user interface
- **Vanilla JavaScript**: Client-side functionality without additional frameworks

## Deployment Strategy

The application is designed for deployment on Replit with the following considerations:

1. **Environment Configuration**
   - Uses environment variables for sensitive configuration
   - Configurable session secrets
   - Debug mode for development

2. **File System Management**
   - Automatic directory creation for uploads and compressed files
   - Temporary file storage suitable for containerized environments

3. **Server Configuration**
   - Configured for reverse proxy deployment
   - Supports both development and production environments
   - Host binding to 0.0.0.0 for container compatibility

## User Preferences

Preferred communication style: Simple, everyday language.

## Changelog

Changelog:
- July 07, 2025. Initial setup