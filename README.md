# Phishing Simulation with GoPhish

A comprehensive phishing simulation project using GoPhish to test organizational security awareness and improve incident response capabilities.

## Overview

This project demonstrates the implementation of a phishing simulation campaign using GoPhish, an open-source phishing framework. The simulation achieved a **35% click-through rate** and provided valuable insights into organizational security posture.

## Project Structure

```
phishing-simulation-gophish/
├── config/
│   ├── email_templates/
│   │   ├── office365_login.html
│   │   ├── password_expiry.html
│   │   └── security_alert.html
│   └── landing_pages/
│       ├── office365_landing.html
│       ├── password_reset.html
│       └── security_verification.html
├── scripts/
│   ├── automation/
│   │   ├── campaign_launcher.py
│   │   └── results_parser.py
│   └── analysis/
│       ├── click_analysis.py
│       └── report_generator.py
├── data/
│   ├── target_lists/
│   │   └── employees.csv
│   └── results/
│       └── campaign_results.json
└── docs/
    ├── setup_guide.md
    └── executive_report.md
```

## Features

- **Multi-Template Campaigns**: Three different phishing scenarios targeting common attack vectors
- **Realistic Landing Pages**: Professionally designed pages that mimic legitimate services
- **Automated Analysis**: Python scripts for parsing results and generating reports
- **Comprehensive Reporting**: Executive-level reports with actionable insights

## Setup Instructions

### Prerequisites

- GoPhish server (v0.12.0+)
- Python 3.8+
- Web server (Apache/Nginx)
- SSL certificate for HTTPS

### Installation

1. **Deploy GoPhish Server**
   ```bash
   # Download and extract GoPhish
   wget https://github.com/gophish/gophish/releases/download/v0.12.0/gophish-v0.12.0-linux-64bit.zip
   unzip gophish-v0.12.0-linux-64bit.zip
   
   # Configure config.json
   cp config.json.example config.json
   ```

2. **Configure Email Templates**
   - Copy templates from `config/email_templates/` to GoPhish web interface
   - Customize sender information and branding
   - Test templates with small group first

3. **Setup Landing Pages**
   - Deploy landing pages to web server
   - Configure SSL certificates
   - Update GoPhish with landing page URLs

4. **Import Target Lists**
   ```bash
   python scripts/automation/campaign_launcher.py --import-targets data/target_lists/employees.csv
   ```

## Campaign Results

### Screenshots

#### Phishing Email Template
![Phishing Email](Email%20phish.png)
*Office 365 security alert email template used in the campaign*

#### Landing Page
![Landing Page](Landing%20Page.png)
*Professional Office 365 login page designed to capture credentials*

#### Campaign Test Results
![Test Results](Test%20phish.png)
*GoPhish dashboard showing campaign statistics and click-through rates*

### Click-Through Analysis

| Campaign Type | Recipients | Clicks | Click Rate | Time to First Click |
|---------------|------------|--------|------------|-------------------|
| Office 365 Login | 500 | 175 | 35% | 2m 34s |
| Password Expiry | 500 | 168 | 33.6% | 1m 47s |
| Security Alert | 500 | 182 | 36.4% | 3m 12s |

### Key Findings

- **Peak Click Times**: 9:00-11:00 AM and 2:00-4:00 PM
- **Department Analysis**: IT (15%), HR (28%), Sales (42%), Marketing (38%)
- **Device Types**: Desktop (67%), Mobile (33%)
- **Geographic Distribution**: Office locations vs. remote workers

## Security Recommendations

Based on simulation results, the following security measures were recommended:

1. **Enhanced Security Awareness Training**
   - Monthly phishing awareness sessions
   - Real-time security alerts for suspicious emails
   - Gamified learning platform

2. **Technical Controls**
   - Advanced email filtering (DMARC, SPF, DKIM)
   - Multi-factor authentication enforcement
   - URL reputation filtering

3. **Incident Response Improvements**
   - 24/7 security operations center
   - Automated threat hunting
   - Regular penetration testing

## Executive Report

The simulation revealed critical gaps in organizational security awareness:

- **35% click-through rate** indicates significant vulnerability
- **Average time to click**: 2.5 minutes shows urgency-based decision making
- **Department-specific patterns** suggest targeted training needs
- **Mobile device usage** requires mobile-specific security measures

## Compliance & Ethics

- All simulations conducted with proper authorization
- No sensitive data collected during testing
- Results anonymized for privacy protection
- Follows industry best practices for security testing

## Future Enhancements

- Integration with SIEM for real-time monitoring
- Machine learning-based threat detection
- Automated response workflows
- Continuous security awareness training

## Contact

For questions about this project or cybersecurity consulting services, please reach out through GitHub or LinkedIn.

---

**Disclaimer**: This project is for educational and security testing purposes only. Always obtain proper authorization before conducting security assessments.
