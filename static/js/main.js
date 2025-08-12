// WAUU Compressor JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // File upload handling
    const fileInput = document.getElementById('file');
    const filePreview = document.getElementById('filePreview');
    const uploadForm = document.getElementById('uploadForm');
    const submitBtn = document.getElementById('submitBtn');
    const submitText = document.getElementById('submitText');
    const operationSelect = document.getElementById('operation');

    // Update submit button text based on operation
    if (operationSelect) {
        operationSelect.addEventListener('change', function() {
            const operation = this.value;
            if (operation === 'compress') {
                submitText.textContent = 'Compress File';
                submitBtn.innerHTML = '<i class="fas fa-compress-alt me-2"></i><span id="submitText">Compress File</span>';
            } else {
                submitText.textContent = 'Decompress File';
                submitBtn.innerHTML = '<i class="fas fa-expand-arrows-alt me-2"></i><span id="submitText">Decompress File</span>';
            }
        });
    }

    // File input change handler
    if (fileInput) {
        fileInput.addEventListener('change', function() {
            const file = this.files[0];
            if (file) {
                displayFilePreview(file);
                validateFile(file);
            } else {
                hideFilePreview();
            }
        });
    }

    // Form submission handler
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            const file = fileInput.files[0];
            if (!file) {
                e.preventDefault();
                showAlert('Please select a file first.', 'danger');
                return;
            }

            if (!validateFile(file)) {
                e.preventDefault();
                return;
            }

            // Show loading state
            showLoadingState();
        });
    }

    // Display file preview
    function displayFilePreview(file) {
        const fileName = document.getElementById('fileName');
        const fileSize = document.getElementById('fileSize');
        const fileType = document.getElementById('fileType');

        if (fileName && fileSize && fileType) {
            fileName.textContent = file.name;
            fileSize.textContent = formatFileSize(file.size);
            fileType.textContent = getFileType(file.name);
            
            filePreview.style.display = 'block';
            filePreview.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        }
    }

    // Hide file preview
    function hideFilePreview() {
        if (filePreview) {
            filePreview.style.display = 'none';
        }
    }

    // Validate file
    function validateFile(file) {
        const maxSize = 50 * 1024 * 1024; // 50MB
        const allowedTypes = [
            'application/pdf',
            'image/jpeg',
            'image/jpg',
            'image/png',
            'image/gif',
            'text/plain',
            'text/csv',
            'text/markdown',
            'application/gzip',
            'application/x-gzip'
        ];

        const allowedExtensions = [
            '.pdf', '.jpg', '.jpeg', '.png', '.gif', 
            '.txt', '.md', '.csv', '.log', '.gz'
        ];

        // Check file size
        if (file.size > maxSize) {
            showAlert('File size exceeds 50MB limit. Please choose a smaller file.', 'danger');
            return false;
        }

        // Check file extension
        const fileName = file.name.toLowerCase();
        const isValidExtension = allowedExtensions.some(ext => fileName.endsWith(ext));
        
        if (!isValidExtension) {
            showAlert('Invalid file type. Please upload PDF, image, or text files.', 'danger');
            return false;
        }

        return true;
    }

    // Format file size
    function formatFileSize(bytes) {
        if (bytes === 0) return '0 Bytes';
        
        const k = 1024;
        const sizes = ['Bytes', 'KB', 'MB', 'GB'];
        const i = Math.floor(Math.log(bytes) / Math.log(k));
        
        return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
    }

    // Get file type
    function getFileType(filename) {
        const ext = filename.split('.').pop().toLowerCase();
        const types = {
            'pdf': 'PDF Document',
            'jpg': 'JPEG Image',
            'jpeg': 'JPEG Image',
            'png': 'PNG Image',
            'gif': 'GIF Image',
            'txt': 'Text Document',
            'md': 'Markdown Document',
            'csv': 'CSV Document',
            'log': 'Log File',
            'gz': 'Compressed File'
        };
        return types[ext] || 'Unknown';
    }

    // Show loading state
    function showLoadingState() {
        if (submitBtn) {
            submitBtn.disabled = true;
            submitBtn.classList.add('loading');
            submitBtn.textContent = 'Processing...';
        }
    }

    // Show alert
    function showAlert(message, type) {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show mt-3`;
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        const container = document.querySelector('.container');
        if (container) {
            container.insertBefore(alertDiv, container.firstChild);
            
            // Auto-dismiss after 5 seconds
            setTimeout(() => {
                if (alertDiv.parentNode) {
                    alertDiv.remove();
                }
            }, 5000);
        }
    }

    // Drag and drop functionality
    if (fileInput) {
        const dropZone = fileInput.closest('.card');
        
        if (dropZone) {
            dropZone.addEventListener('dragover', function(e) {
                e.preventDefault();
                this.classList.add('drag-over');
            });

            dropZone.addEventListener('dragleave', function(e) {
                e.preventDefault();
                this.classList.remove('drag-over');
            });

            dropZone.addEventListener('drop', function(e) {
                e.preventDefault();
                this.classList.remove('drag-over');
                
                const files = e.dataTransfer.files;
                if (files.length > 0) {
                    fileInput.files = files;
                    displayFilePreview(files[0]);
                    validateFile(files[0]);
                }
            });
        }
    }

    // Smooth scrolling for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Auto-dismiss alerts
    setTimeout(() => {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            if (alert.querySelector('.btn-close')) {
                setTimeout(() => {
                    if (alert.parentNode) {
                        alert.style.opacity = '0';
                        alert.style.transform = 'translateY(-10px)';
                        setTimeout(() => alert.remove(), 300);
                    }
                }, 5000);
            }
        });
    }, 100);
});

// Add drag-over styles
const style = document.createElement('style');
style.textContent = `
    .drag-over {
        border: 2px dashed var(--wauu-secondary) !important;
        background-color: rgba(59, 130, 246, 0.1) !important;
        transform: scale(1.02);
        transition: all 0.3s ease;
    }
`;
document.head.appendChild(style);
