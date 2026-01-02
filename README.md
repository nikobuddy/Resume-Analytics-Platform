# Resume Analytics Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A comprehensive platform for extracting and analyzing resume data from PDF files with a professional web-based analytics dashboard.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Dashboard](#-dashboard) • [Contributing](#-contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Installation](#-installation)
- [Usage](#-usage)
- [Dashboard](#-dashboard)
- [Project Structure](#-project-structure)
- [Technology Stack](#-technology-stack)
- [Contributing](#-contributing)
- [Security](#-security)
- [License](#-license)
- [Author](#-author)

## 🎯 Overview

Resume Analytics Platform is a powerful tool designed to extract comprehensive information from resume PDFs and provide detailed analytics through a modern web dashboard. It supports both text-based and image-based PDFs using multiple extraction methods including OCR technology.

### Key Capabilities

- **Multi-format PDF Support**: Handles text-based, image-based, and scanned PDFs
- **Comprehensive Data Extraction**: Extracts name, email, phone, skills, education, experience, projects, and summary
- **Professional Analytics Dashboard**: Modern web interface with charts, statistics, and visualizations
- **Advanced Features**: Search, filter, sort, and export capabilities
- **Duplicate Detection**: Automatically removes duplicate entries
- **Column Resizing**: Customizable table column widths

## ✨ Features

### Data Extraction
- ✅ **Contact Information**: Name, Email, Phone Number
- ✅ **Skills Detection**: Automatic skill identification from 50+ keywords
- ✅ **Education Details**: Degree and qualification extraction
- ✅ **Work Experience**: Experience information extraction
- ✅ **Projects**: Project descriptions and details
- ✅ **Summary**: Resume objective/summary extraction

### Analytics Dashboard
- ✅ **Summary Statistics**: Total resumes, extraction rates, success metrics
- ✅ **Visual Charts**: Pie charts, bar graphs, and doughnut charts
- ✅ **Skills Analysis**: Top skills identification with frequency analysis
- ✅ **Status Distribution**: Success/Partial/Failed breakdown
- ✅ **Data Completeness**: Field-by-field coverage metrics
- ✅ **Searchable Database**: Full-text search across all fields
- ✅ **Advanced Filtering**: Filter by status, search by keywords
- ✅ **Sortable Columns**: Click headers to sort data
- ✅ **Column Resizing**: Adjust column widths with +/- controls
- ✅ **Export Functionality**: Download data as CSV

### Technical Features
- ✅ **Multiple PDF Libraries**: pdfplumber, PyMuPDF, PyPDF2
- ✅ **OCR Support**: Tesseract OCR for image-based PDFs
- ✅ **Error Handling**: Comprehensive error handling and logging
- ✅ **Responsive Design**: Works on desktop, tablet, and mobile
- ✅ **Modern UI**: Professional cascading design with animations

## 📸 Screenshots

### Dashboard Overview
The dashboard provides a comprehensive view of all extracted resume data with professional analytics and visualizations.

### Analytics Section
Advanced analytics including status distribution, data completeness, and skills analysis.

## 🚀 Installation

### Prerequisites

1. **Python 3.7+** installed on your system
2. **Tesseract OCR** (for image-based PDFs)
3. **Poppler** (for PDF to image conversion)

### Install System Dependencies

**macOS:**
```bash
brew install tesseract poppler
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install tesseract-ocr poppler-utils
```

**Windows:**
- Tesseract: Download from [GitHub](https://github.com/UB-Mannheim/tesseract/wiki)
- Poppler: Download from [GitHub](https://github.com/oschwartz10612/poppler-windows/releases/)

### Install Python Dependencies

```bash
# Clone the repository
git clone https://github.com/nikobuddy/resume-email-identifier.git
cd resume-email-identifier

# Install dependencies
pip3 install -r requirements.txt
```

## 📖 Usage

### Step 1: Extract Data from PDFs

1. Place your resume PDF files in the `pdf/` folder

2. Run the extractor:
```bash
python3 resume_extractor.py --overwrite
```

**Options:**
- `--overwrite` or `-o`: Overwrite existing CSV file instead of appending

**Reprocessing PDFs:**
If you need to reprocess PDFs from the `scan pdf/` folder:
```bash
python3 reset_and_reprocess.py --clear-csv
```

### Step 2: View Analytics Dashboard

1. Start the web server:
```bash
python3 app.py
```

2. Open your browser and navigate to:
```
http://localhost:5001
```

**Note**: The dashboard runs on port 5001 to avoid conflicts with macOS AirPlay Receiver.

## 🎨 Dashboard

The professional analytics dashboard includes:

### Hero Section
- Overview metrics: Success rate, average skills, data completeness
- Key performance indicators

### Statistics Cards
- Total Resumes
- With Email / Phone / Skills / Education
- Success Rate
- Data Completeness Score

### Advanced Analytics
- **Status Distribution**: Visual breakdown of extraction status
- **Data Completeness**: Field-by-field coverage with progress bars
- **Extraction Status Chart**: Overview of data extraction
- **Top Skills Chart**: Most common skills visualization

### Resume Database
- **Searchable Table**: Full-text search across all fields
- **Sortable Columns**: Click headers to sort
- **Resizable Columns**: Adjust widths with +/- buttons
- **Status Filtering**: Filter by Success/Partial/Failed
- **Export to CSV**: Download filtered data

## 📁 Project Structure

```
resume-email-identifier/
├── pdf/                      # Input folder for PDF resumes
├── scan pdf/                 # Processed PDFs moved here
├── extracted_data.csv        # Output CSV (gitignored)
│
├── resume_extractor.py       # Main extraction script
├── app.py                    # Flask web application
├── reset_and_reprocess.py    # Utility to reprocess PDFs
├── start_dashboard.sh        # Dashboard startup script
│
├── templates/
│   └── dashboard.html        # Main dashboard template
│
├── static/
│   ├── css/
│   │   └── dashboard.css     # Professional styling
│   └── js/
│       └── dashboard.js      # Interactive features
│
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── LICENSE                   # MIT License
├── CONTRIBUTING.md           # Contribution guidelines
└── .gitignore               # Git ignore rules
```

## 🛠 Technology Stack

### Backend
- **Python 3.7+**: Core language
- **Flask**: Web framework
- **pdfplumber**: PDF text extraction
- **PyMuPDF (fitz)**: Advanced PDF processing
- **PyPDF2**: PDF fallback extraction
- **pytesseract**: OCR for image-based PDFs
- **pdf2image**: PDF to image conversion

### Frontend
- **HTML5/CSS3**: Modern web standards
- **JavaScript (ES6+)**: Interactive features
- **Bootstrap 5**: Responsive framework
- **Chart.js**: Data visualization
- **Font Awesome**: Icons

## 📊 Output Format

The CSV file contains the following columns:

| Column | Description |
|--------|-------------|
| `filename` | Name of the PDF file |
| `name` | Extracted name from resume |
| `email` | Email address |
| `phone` | Phone number |
| `skills` | Comma-separated list of skills |
| `education` | Education details |
| `experience` | Work experience information |
| `projects` | Project details |
| `summary` | Resume summary/objective |
| `status` | Processing status (Success/Partial/Error) |

## 🔧 How It Works

### Extraction Process

1. **Text Extraction**:
   - Primary: pdfplumber (text-based PDFs)
   - Fallback 1: PyMuPDF (robust extraction)
   - Fallback 2: PyPDF2 (additional fallback)
   - OCR: Tesseract (image-based PDFs)

2. **Data Extraction**:
   - **Email**: Comprehensive regex patterns
   - **Phone**: Multiple format matching (US, international)
   - **Skills**: Keyword detection + pattern matching
   - **Education/Experience**: Section-based extraction
   - **Name**: Pattern recognition in header sections

3. **Data Processing**:
   - Duplicate removal (based on filename)
   - Sorting (Success → Partial → Failed, then alphabetically)
   - CSV export with UTF-8 encoding

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please read [CONTRIBUTING.md](CONTRIBUTING.md) for details on our code of conduct and the process for submitting pull requests.

We also have:
- [Code of Conduct](CODE_OF_CONDUCT.md) - Our community standards
- [Security Policy](SECURITY.md) - How to report security issues
- [Project Structure](PROJECT_STRUCTURE.md) - Codebase organization
- [Quick Start Guide](QUICKSTART.md) - Get started in 5 minutes

## 🔒 Security

For security concerns, please see [SECURITY.md](SECURITY.md).

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Nisarga Lokhande**

- GitHub: [@nikobuddy](https://github.com/nikobuddy)
- LinkedIn: [Nisarga Lokhande](https://www.linkedin.com/in/nslokhande/)
- Email: nisargalokhande@gmail.com

---

<div align="center">

**⭐ If you find this project helpful, please give it a star! ⭐**

Made with ❤️ by [Nisarga Lokhande](https://github.com/nikobuddy)

</div>
