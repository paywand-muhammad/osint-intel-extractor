# OSINT Intel Extractor

A lightweight Python command-line tool designed for Cyber Threat Intelligence (CTI) and open-source intelligence (OSINT) workflows. This script automates the tedious task of parsing messy, raw log files to instantly isolate and extract critical indicators of compromise (IoCs) and data points.

## 🛠️ Features

Using optimized Regular Expressions (Regex), this tool scans unstructured text fields and extracts:
* **IPv4 Addresses:** Targets standard quad-dotted network identifiers.
* **Target Domains:** Automatically filters and finds specified top-level domains (`.com`, `.org`, `.mos`).
* **Email Addresses:** Extracts communications endpoints used by targets or system administrators.
* **Phone Numbers:** Identifies standard structured telephone records (`XXX-XXX-XXXX`).

## 📋 How It Works

Instead of checking files line-by-line using restrictive conditional branches, the script reads the entire target log payload into memory. It leverages Python's `re.findall()` engine to map out all target patterns globally, passing the outputs through distinct iteration loops to unpack clean string data directly to the terminal interface—completely free of raw list structures.

## 🚀 Getting Started

### Prerequisites
* Python 3.x Installed

### Installation & Usage
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_GITHUB_USERNAME/intel-extractor.git](https://github.com/YOUR_GITHUB_USERNAME/intel-extractor.git)