# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-02

### Added
- Initial release of Resume Analytics Platform
- Comprehensive PDF text extraction with multiple fallback methods
- OCR support for image-based PDFs using Tesseract
- Professional web-based analytics dashboard
- Data extraction for: Name, Email, Phone, Skills, Education, Experience, Projects, Summary
- Advanced analytics including:
  - Status distribution charts
  - Data completeness metrics
  - Top skills analysis
  - Extraction status visualization
- Interactive resume database with:
  - Full-text search functionality
  - Column sorting capabilities
  - Column resizing controls
  - Status filtering
  - CSV export feature
- Duplicate detection and removal
- Responsive design for all devices
- Modern cascading UI with animations
- Professional styling and visualizations

### Features
- Multi-format PDF support (text-based, image-based, scanned)
- Multiple extraction libraries (pdfplumber, PyMuPDF, PyPDF2)
- Comprehensive error handling and logging
- Automatic file organization (pdf → scan pdf)
- Real-time analytics dashboard
- Export functionality

### Technical
- Python 3.7+ support
- Flask web framework
- Chart.js for visualizations
- Bootstrap 5 for responsive design
- Font Awesome icons

