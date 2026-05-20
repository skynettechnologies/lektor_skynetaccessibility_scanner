# SkynetAccessibility Scanner — Lektor Plugin

## Overview

SkynetAccessibility Scanner is a powerful Lektor accessibility testing and scanning plugin designed to help organizations identify, monitor, and fix accessibility issues across their websites. It enables businesses, agencies, and government organizations to maintain compliance with global accessibility standards while improving user experience for all visitors.

Built for Lektor 3.3+, this plugin provides automated scanning, detailed reporting, and continuous monitoring — making accessibility management simple and scalable.

[**Start 10-Days Free Trial!**](https://skynetaccessibilityscan.com/trial-subscription)

## Why use SkynetAccessibility Scanner?

Accessibility is not a one-time task. With evolving standards and legal requirements, websites require continuous monitoring and improvements. This plugin helps you:

- Detect accessibility issues automatically
- Track compliance across multiple pages
- Prioritize fixes with actionable recommendations
- Maintain long-term accessibility compliance

It acts as both an accessibility checker and compliance testing tool, helping teams proactively manage accessibility risks.

## Features

- Automated Accessibility Scanning
- Detailed auto-generated reports with severity levels, issue descriptions, and clear remediation guidance
- Sitemap-Based Scanning and Monitoring
- Multi-Resolution Monitoring
- Set up weekly, monthly, or quarterly scheduled ongoing accessibility compliance monitoring
- Supports scanning in 190+ languages, making it ideal for global websites
- Seamlessly integrates with the All in One Accessibility dashboard for centralized management

### Supported Global Accessibility Compliance Standards

- WCAG 2.0, 2.1, 2.2
- ADA
- Section 508
- EAA EN 301 549 (EU)
- UK Equality Act
- Australian DDA
- Canada ACA
- Ontario AODA
- California Unruh
- Israeli Standard 5568
- Germany BITV 2.0
- France RGAA
- Spain UNE 139803
- Italy Stanca Act
- Indian RPD Act
- GIGW 3.0
- Brazilian Inclusion Law LBI 13.146/2015
- Japan JIS X 8341

### Key Benefits for Lektor Users

- Works directly within the Lektor ecosystem
- Reduces manual accessibility testing efforts
- Helps improve user experience for people with disabilities
- Supports legal and compliance requirements
- Scales across multiple Lektor websites and projects

### Pricing

- 10 Days free trial

#### Single Site

- Small Site (Up to 25 pages): $9/month
- Medium Site (Up to 250 pages): $19/month
- Large Site (Up to 1000 pages): $89/month
- Extra Large Site (Up to 2500 pages): $199/month

#### Multi-site

- Silver (3 websites, up to 1500 pages): $129/month
- Gold (5 websites, up to 2500 pages): $219/month
- Platinum (10 websites, up to 5000 pages): $399/month

### Paid Add-ons

- Manual Accessibility Audit Report
- Manual Accessibility Remediation
- PDF/Document Accessibility Remediation
- VPAT Report / Accessibility Conformance Report (ACR)

## How It Works

- **Scan Your Website** – Run automated scans to detect accessibility issues.
- **Review Reports** – Access prioritized issue lists with remediation recommendations.
- **Monitor & Maintain** – Keep your website accessible with ongoing monitoring.

## Installation

### Prerequisites

- Python 3.8+
- Lektor 3.3+

### Step 1 — Install the plugin via pip

```bash
pip install lektor-skynetaccessibility-scanner
```

### Step 2 — Add the plugin to your Lektor project

```bash
lektor plugins add lektor-skynetaccessibility-scanner
```

### Step 3 — Create a config file

Create `configs/skynetaccessibility-scanner.ini` inside your Lektor project folder:

```ini
[scanner]
website_domain = https://yoursite.com
page_path = /skynet-scanner
```

> Set `website_domain` to your public website URL. This pre-fills the scanner input. Leave it blank to enter the scan manually in the scanner UI.

### Step 4 — Start the Lektor development server

```bash
lektor server
```

### Step 5 — Open the scanner dashboard

Open the admin panel and click **SkynetAccessibility Scanner** in the sidebar, or go directly to:

```
http://127.0.0.1:5000/admin/skynetaccessibility-scanner/
```

## Activation and Deactivation

```bash
# Activate
lektor plugins add lektor-skynetaccessibility-scanner

# Deactivate
lektor plugins remove lektor-skynetaccessibility-scanner
```

## CORS Policy Configuration

To avoid CORS policy issues, ensure the following URLs are allowed in your website's CORS configuration:

| **Domain**                            | **Description**                           | **Usage**                |
|---------------------------------------|-------------------------------------------|--------------------------|
| `https://skynetaccessibilityscan.com` | Skynet Accessibility Scan (Global Domain) | API access and resources |

## Screenshots

![SkynetAccessibility_Scanner_Image_1](https://www.skynettechnologies.com/sites/default/files/SkynetAccessibilityScanner/SkynetAccessibility_Scanner_Image_1.jpg)
![SkynetAccessibility_Scanner_Image_2](https://www.skynettechnologies.com/sites/default/files/SkynetAccessibilityScanner/SkynetAccessibility_Scanner_Image_2.jpg)
![SkynetAccessibility_Scanner_Image_3](https://www.skynettechnologies.com/sites/default/files/SkynetAccessibilityScanner/SkynetAccessibility_Scanner_Image_3.jpg)
![SkynetAccessibility_Scanner_Image_4](https://www.skynettechnologies.com/sites/default/files/SkynetAccessibilityScanner/SkynetAccessibility_Scanner_Image_4.jpg)

## Video

[![SkynetAccessibility Scanner](https://img.youtube.com/vi/g0RNlTOQImY/0.jpg)](https://www.youtube.com/watch?v=g0RNlTOQImY)

## Getting Started

- Visit [WCAG Accessibility Scanning and Monitoring](https://www.skynettechnologies.com/accessibility-scanning-and-monitoring)
- Request a demo or [sign up for a free trial](https://skynetaccessibilityscan.com/trial-subscription)
- Configure website domains and customize scan settings
- Start monitoring WCAG compliance, track issues, and download detailed audit reports

## Submit a Support Request

Please visit our **[support page](https://www.skynettechnologies.com/report-accessibility-problem)** and fill out the form. Our team will get back to you as soon as possible.

## Send Us an Email

**[hello@skynettechnologies.com](mailto:hello@skynettechnologies.com)**

## Accessibility Partnership Opportunities

### [Accessibility Agency Partnership](https://www.skynettechnologies.com/agency-partners)

Partner with us as an agency to provide comprehensive accessibility solutions to your existing clients.

### [Accessibility Affiliate Partnership](https://www.skynettechnologies.com/affiliate-partner)

Join our affiliate program and earn commissions by promoting SkynetAccessibility Scanner.

For more details, visit the **[Accessibility Partnership Opportunities Page](https://www.skynettechnologies.com/partner-program)**.

## Credits

This **Accessibility Scanning Monitoring Application** is developed and maintained by **[Skynet Technologies USA LLC](https://www.skynettechnologies.com)**.
