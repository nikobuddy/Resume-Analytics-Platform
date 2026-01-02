# Quick Start Guide

Get up and running with Resume Analytics Platform in minutes!

## 🚀 Quick Setup (5 minutes)

### 1. Install Dependencies

**macOS:**
```bash
brew install tesseract poppler
pip3 install -r requirements.txt
```

**Linux:**
```bash
sudo apt-get install tesseract-ocr poppler-utils
pip3 install -r requirements.txt
```

### 2. Add Your PDFs

Place your resume PDF files in the `pdf/` folder:
```bash
cp /path/to/resumes/*.pdf pdf/
```

### 3. Extract Data

```bash
python3 resume_extractor.py --overwrite
```

### 4. View Dashboard

```bash
python3 app.py
```

Open http://localhost:5001 in your browser.

## 📋 What You'll See

- **Hero Stats**: Overview metrics at the top
- **Statistics Cards**: Key performance indicators
- **Analytics Section**: Charts and visualizations
- **Skills Analysis**: Top skills breakdown
- **Resume Database**: Searchable, sortable table

## 🎯 Common Tasks

### Reprocess PDFs
```bash
python3 reset_and_reprocess.py --clear-csv
python3 resume_extractor.py --overwrite
```

### Export Data
Click the "Export" button in the dashboard table footer.

### Search Resumes
Use the search box in the Resume Database section.

## ❓ Need Help?

- Check the [README.md](README.md) for detailed documentation
- Review [CONTRIBUTING.md](CONTRIBUTING.md) for development setup
- Open an issue on GitHub for bugs or questions

---

**Happy Analyzing! 🎉**

