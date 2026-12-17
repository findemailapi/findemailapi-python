# FindEmailAPI for Python

Find work emails, verify batches and check domain mail records. Requires Python 3.9+ and uses only the standard library at runtime.

## Run a free check

```sh
python -m pip install git+https://github.com/findemailapi/findemailapi-python.git
```

```python
from findemailapi import FindEmailAPI

client = FindEmailAPI(timeout=120)
health = client.domain_health("findemailapi.com")["data"]
print(health["has_mx"], health["has_spf"], health["has_dmarc"])
print(client.disposable("example.org")["data"]["is_disposable"])
```

## Authenticated methods

Set `FINDEMAILAPI_API_KEY` from the [dashboard](https://findemailapi.com/dashboard/) in your server environment. Keep credentials out of source control.

| Method | Input |
| --- | --- |
| `find_email(first_name, last_name, domain)` | Name and company domain |
| `verify_email(email)` | One address |
| `bulk_verify(emails)` | 1–100 addresses |
| `bulk_find(leads)` | 1–50 dictionaries with first_name, last_name and domain |
| `account()` | No arguments |

Read results from `data` and billing from `meta.billing`. HTTP failures raise `FindEmailAPIError` with a status and payload. Avoid automatically repeating paid requests after timeouts.

Run `python -m unittest` from the repository for offline tests.

[FindEmailAPI](https://findemailapi.com) · [API reference](https://findemailapi.com/docs/) · [Bulk verifier](https://findemailapi.com/bulk-email-verifier/) · [Remote MCP](https://findemailapi.com/mcp?ch=directory) · [Support](mailto:support@findemailapi.com)
