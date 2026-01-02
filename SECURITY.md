# Security Policy

## Supported Versions

We release patches for security vulnerabilities. Which versions are eligible for receiving such patches depends on the CVSS v3.0 Rating:

| Version | Supported          |
| ------- | ------------------ |
| 1.0.x   | :white_check_mark: |

## Reporting a Vulnerability

If you discover a security vulnerability, please send an email to nisargalokhande@gmail.com. Please include:

- A description of the vulnerability
- Steps to reproduce the issue
- Potential impact
- Suggested fix (if any)

We will respond within 48 hours and work with you to address the issue.

## Security Best Practices

When using this project:

1. **Never commit sensitive data**: Ensure PDFs containing personal information are not committed to version control
2. **Use secure connections**: When deploying, use HTTPS
3. **Keep dependencies updated**: Regularly update Python packages
4. **Review extracted data**: Always review extracted data before sharing or storing

## Data Privacy

This tool processes PDF files that may contain personal information. Users are responsible for:

- Ensuring proper handling of extracted data
- Complying with data protection regulations (GDPR, etc.)
- Securing the extracted CSV files
- Not sharing sensitive information publicly

