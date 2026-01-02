# Project Structure

This document describes the organization of the Resume Analytics Platform codebase.

## Directory Structure

```
resume-email-identifier/
│
├── .github/                          # GitHub configuration
│   ├── workflows/                    # CI/CD workflows
│   │   └── python-app.yml           # Python linting workflow
│   ├── ISSUE_TEMPLATE/              # Issue templates
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── FUNDING.yml                  # Sponsorship info
│   └── PULL_REQUEST_TEMPLATE.md     # PR template
│
├── pdf/                              # Input folder (gitignored)
│   └── *.pdf                        # Place resume PDFs here
│
├── scan pdf/                        # Processed PDFs (gitignored)
│   └── *.pdf                        # Moved here after processing
│
├── static/                          # Static assets
│   ├── css/
│   │   └── dashboard.css            # Professional dashboard styling
│   └── js/
│       └── dashboard.js             # Interactive features & charts
│
├── templates/                       # HTML templates
│   └── dashboard.html               # Main dashboard template
│
├── app.py                           # Flask web application
├── resume_extractor.py              # Main PDF extraction script
├── reset_and_reprocess.py           # Utility for reprocessing PDFs
├── start_dashboard.sh              # Dashboard startup script
│
├── requirements.txt                 # Python dependencies
├── README.md                        # Main documentation
├── LICENSE                          # MIT License
├── CONTRIBUTING.md                  # Contribution guidelines
├── CODE_OF_CONDUCT.md              # Code of conduct
├── CHANGELOG.md                     # Version history
├── QUICKSTART.md                    # Quick start guide
├── PROJECT_STRUCTURE.md             # This file
└── .gitignore                       # Git ignore rules
```

## File Descriptions

### Core Application Files

- **`app.py`**: Flask web server and API endpoints
  - Routes: `/`, `/api/resumes`, `/api/analytics`, `/api/skills`
  - Analytics calculation and data processing

- **`resume_extractor.py`**: Main extraction engine
  - PDF text extraction (multiple methods)
  - Data parsing (email, phone, skills, etc.)
  - CSV export functionality

- **`reset_and_reprocess.py`**: Utility script
  - Moves PDFs back from `scan pdf/` to `pdf/`
  - Optionally clears CSV file

### Frontend Files

- **`templates/dashboard.html`**: Main dashboard UI
  - Hero section, statistics cards
  - Analytics charts section
  - Resume database table

- **`static/css/dashboard.css`**: Professional styling
  - Modern cascading UI design
  - Responsive layouts
  - Animations and transitions

- **`static/js/dashboard.js`**: Interactive features
  - Chart initialization (Chart.js)
  - Table sorting and filtering
  - Column resizing functionality
  - Search implementation

### Documentation Files

- **`README.md`**: Comprehensive project documentation
- **`QUICKSTART.md`**: Quick setup guide
- **`CONTRIBUTING.md`**: Contribution guidelines
- **`CODE_OF_CONDUCT.md`**: Community standards
- **`CHANGELOG.md`**: Version history
- **`LICENSE`**: MIT License

### Configuration Files

- **`requirements.txt`**: Python package dependencies
- **`.gitignore`**: Files to exclude from version control
- **`.github/workflows/`**: CI/CD automation

## Data Flow

1. **Input**: PDFs placed in `pdf/` folder
2. **Processing**: `resume_extractor.py` processes each PDF
3. **Output**: Data saved to `extracted_data.csv`
4. **Visualization**: `app.py` serves dashboard with analytics
5. **Storage**: Processed PDFs moved to `scan pdf/` folder

## Key Components

### Extraction Pipeline
```
PDF → Text Extraction → Data Parsing → CSV Export
```

### Dashboard Pipeline
```
CSV Data → Analytics Calculation → JSON → Frontend → Charts/Table
```

## Dependencies

### Python Packages
- Flask: Web framework
- pdfplumber, PyMuPDF, PyPDF2: PDF processing
- pytesseract, pdf2image: OCR support
- Pillow: Image processing

### System Requirements
- Python 3.7+
- Tesseract OCR
- Poppler utilities

## Extension Points

- **New Extractors**: Add to `resume_extractor.py`
- **New Analytics**: Extend `get_analytics()` in `app.py`
- **New Charts**: Add to `dashboard.js` and `dashboard.html`
- **New Fields**: Update CSV structure and extraction logic

