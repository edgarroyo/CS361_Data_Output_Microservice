# Data Formatting Microservice

## Overview

The **Data Formatting Microservice** is a REST API that receives structured JSON data and returns a clean, human-readable string representation of that data.  

The service ensures that:

- All key-value pairs are displayed clearly
- The formatting structure is consistent and predictable
- Numeric values are preserved exactly as received
- Invalid requests return structured JSON error responses

---

# Technology Stack

- Python 3
- Flask
- Flask-RESTful
- REST API architecture

---

# Installation

## 1. Clone the repository

```bash
git clone <repository-url>
cd DataFormattingMicroservice
```

## 2. Create a virtual environment

```bash
python3 -m venv venv
```

## 3. Activate the virtual environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

## 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Microservice

Start the server:

```bash
python main.py
```

The service will start on:

```
http://127.0.0.1:5002
```

---

# API Endpoint

## Format Data

### POST `/format`

This endpoint receives structured JSON input and returns a formatted readable string.

### Example Request

```
POST http://127.0.0.1:5002/format
Content-Type: application/json
```

Request body:

```json
{
  "numbers": [10, 20.5, 30],
  "label": "Weekly Expenses",
  "category": "Budget"
}
```

### Example Response

```json
{
  "formatted_output": "---------------------\ncategory : Budget\nlabel    : Weekly Expenses\nnumbers  : [10, 20.5, 30]"
}
```

---

# Error Handling

The microservice validates incoming requests and returns descriptive error messages.

### Example Invalid Request

```json
{
  "label": "Weekly Expenses"
}
```

### Example Error Response

```json
{
  "error": "Missing required key: 'numbers'."
}
```

---

# Validation Rules

The service checks that:

- The request body is valid JSON
- The request body is a JSON object
- The required key `numbers` exists
- `numbers` is a list
- All elements in the list are numeric values

If any of these rules fail, a JSON error response is returned.

---

# Example Formatted Output

```
---------------------
category : Budget
label    : Weekly Expenses
numbers  : [10, 20.5, 30]
```

The output maintains:

- consistent structure
- aligned key-value pairs
- original numeric values
- sorting

---

# Testing the Microservice

A simple client script is included for testing.

Run the test file:

```bash
python test_client.py
```

The test script sends requests to the microservice and prints the responses.
