# Security Header Checker

A Python tool that checks whether a website sends common HTTP security headers.

## Features
- Checks four security headers:
  - `Content-Security-Policy`
  - `X-Frame-Options`
  - `Strict-Transport-Security`
  - `X-Content-Type-Options`
- Shows each header as OK or Missing
- Shows the HTTP status code
- Adds `https://` if no scheme is given
- Handles request errors without crashing

## Installation
```
pip install requests
```

## Usage
```
python headers.py
```

Enter a URL such as `github.com`. For HTTP-only servers, type `http://` explicitly.

## Limitations
An OK result means the header is present, not that it is configured securely.

## Note
Use only on websites you own or are permitted to test.