# Omidpay Python

Python client for the OmidPay payment gateway with both synchronous and asynchronous clients.

## Base URL

http://ref.omidpayment.ir/ref-payment/RestServices/mts/

## Project Directory

```
omidpay-python/
├── pyproject.toml
├── README.md
├── LICENSE
├── .gitignore
└── src/
    └── omidpay/
        ├── __init__.py
        ├── client.py
        ├── config.py
        ├── exceptions.py
        │
        ├── http/
        │   ├── __init__.py
        │   ├── base.py              # abstract base http client
        │   ├── sync_client.py
        │   └── async_client.py
        │
        ├── resources/
        │   ├── __init__.py
        │   ├── base.py
        │   ├── auth.py
        │   ├── bill.py
        │   └── transactions.py
        │
        └── models/                  # schemas & enums
            ├── __init__.py
            ├── base.py
            ├── requests.py
            ├── responses.py
            └── enums.py
```

## v0.1.0

- Initial release
- Payment flow implementation (token generation, verification, reversal)
- Transaction reporting
- sync and async support
