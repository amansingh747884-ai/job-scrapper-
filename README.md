# Naukri Job Scraper using Selenium

## 📌 Project Overview

This project is a beginner-friendly web automation application built using **Python** and **Selenium WebDriver**. It automates the process of searching for **Python Developer** jobs on Naukri.com, extracts job details from multiple pages, and saves the collected data into a CSV file.

The project demonstrates how Selenium can be used for browser automation, data extraction, pagination handling, and CSV file generation.

---

## 🚀 Features

* Launches Microsoft Edge using Selenium WebDriver.
* Opens the Naukri.com homepage.
* Automatically closes the welcome popup (if displayed).
* Searches for **Python Developer** jobs.
* Scrapes job details from multiple result pages.
* Extracts:

  * Job Title
  * Company Name
  * Job Location
* Stores the extracted data in a **CSV** file.
* Automatically closes the browser after execution.

---

## 🛠️ Technologies Used

* Python 3
* Selenium WebDriver
* Microsoft Edge
* Edge WebDriver
* CSV Module

---

## 📂 Project Structure

```text
Naukri-Job-Scraper/
│
├── job_scraper.py
├── jobs.csv
├── README.md
└── requirements.txt
```

---

## 📦 Requirements

* Python 3.10 or later
* Microsoft Edge Browser
* Edge WebDriver (compatible with your Edge browser version)
* Selenium

---

## 📥 Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Naukri-Job-Scraper
```

### 2. Install Selenium

```bash
pip install selenium
```

Or install all required packages:

```bash
pip install -r requirements.txt
```

---

## 📄 requirements.txt

```text
selenium
```

---

## ▶️ How to Run

Run the Python script:

```bash
python job_scraper.py
```

The script will:

1. Open Microsoft Edge.
2. Navigate to Naukri.com.
3. Close the popup (if available).
4. Search for **Python Developer**.
5. Collect job details from multiple pages.
6. Save the extracted data into **jobs.csv**.
7. Close the browser.

---

## 📊 Output

A CSV file named **jobs.csv** will be created in the project directory.

Example:

| Title                    | Company          | Location  |
| ------------------------ | ---------------- | --------- |
| Python Developer         | ABC Technologies | Noida     |
| Software Engineer        | XYZ Pvt Ltd      | Bengaluru |
| Backend Python Developer | Tech Solutions   | Hyderabad |

---

## 📚 Selenium Concepts Used

This project covers several important Selenium concepts:

* WebDriver
* Browser Automation
* Element Locators (XPath)
* Explicit Waits (`WebDriverWait`)
* Expected Conditions
* Keyboard Actions (`Keys`)
* Pagination Handling
* Exception Handling
* Data Extraction
* CSV File Handling

---

## 📖 Workflow

```text
Start
   │
   ▼
Launch Microsoft Edge
   │
   ▼
Open Naukri.com
   │
   ▼
Close Popup (if available)
   │
   ▼
Search "Python Developer"
   │
   ▼
Extract Job Details
   │
   ▼
Go to Next Page
   │
   ▼
Repeat Until No More Pages
   │
   ▼
Save Data to jobs.csv
   │
   ▼
Close Browser
```

---

## 🎯 Learning Outcomes

By completing this project, you will learn:

* Selenium WebDriver fundamentals.
* Browser automation using Python.
* Working with dynamic web pages.
* Handling popups and waits.
* Extracting structured data from websites.
* Managing pagination.
* Writing scraped data into CSV files.

---

## 👨‍💻 Author

**Aman Kumar**

A beginner Selenium automation project demonstrating web scraping, browser automation, pagination, and CSV data extraction using Python.
