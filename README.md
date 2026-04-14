# domain-checker

CLI tool to check domain availability via DNS resolution.

## Installation

```bash
pip install -e .
```

## Usage

```bash
domain-checker <domain> [domains...] [options]
```

### Examples

```bash
# Check mysite against default TLDs (com, io, app)
domain-checker mysite

# Check multiple domains
domain-checker mysite example google

# Specify custom TLDs
domain-checker mysite --tlds com io net org

# Show only available domains
domain-checker mysite example --only-available
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `--tlds` | Top-level domains to check | `com io app` |
| `--only-available` | Show only available domains | `false` |

## How it works

Domain availability is determined by DNS resolution — if a domain resolves (has an A record), it's marked as **TAKEN**. This method is fast but may miss domains that exist but lack web hosting.

## Configuration

Edit `domain_checker/config.py` to change the default TLD list:

```python
DEFAULT_TLDS = ["com", "io", "app"]
```
