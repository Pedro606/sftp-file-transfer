# SFTP File Transfer 📂

Automated and professional SFTP file transfer pipeline using Python and Paramiko.

---

## Features

- Secure SFTP uploads
- Automatic file validation
- Logging system
- Automatic file organization
- Environment variable configuration
- Production-ready structure

---

## Project Structure

``` id="a7"
sftp-file-transfer/
├── src/sftp_transfer.py
├── data/input/
├── data/sent/
├── logs/
├── .env
├── requirements.txt
└── README.md
Installation
pip install -r requirements.txt
Configuration

Create a .env file:

SFTP_HOST=example.com
SFTP_PORT=22
SFTP_USERNAME=username
SFTP_PASSWORD=password
REMOTE_DIRECTORY=/upload
Usage

Place files inside:

data/input/

Run:

python src/sftp_transfer.py

Uploaded files will be moved to:

data/sent/
Logging

Logs are stored in:

logs/sftp_transfer.log
Technologies
Python
Paramiko
dotenv
pathlib
logging
Future Improvements
Recursive folder uploads
Retry queue system
Email notifications
Docker support
Web dashboard
License

MIT


---

# 🚀 Como subir no GitHub

## 1. Entrar na pasta

```bash id="a14"
cd "E:\1. TRABALHO\JSL\3. Projetos de melhoria\10. RPA Quick Goiânia\sftp-file-transfer"