# CLI reference, dataset schemas, and workflows

Technical documentation for `universal-price-tracker` (`tools/discount_checker.py` and `data/`).

## Running `discount_checker.py`

```bash
python3 tools/discount_checker.py --claimed-msrp 499 --typical-price 399 --sale-price 349
```

Options:
- `--claimed-msrp`: Crossed-out MSRP shown on store page
- `--typical-price`: Typical average price over past 90 days
- `--sale-price`: Current sale price

All scripts use Python 3.9+ standard library modules only.

## Dataset schemas

- `data/01_non_amazon_stores.csv` (55 rows): `store_name, category, why_needed`
- `data/02_product_categories.csv` (30 rows): `product_category, group, saving_tip`

## Browser extension

For 1-click use inside Chrome tabs without running terminal scripts, install [Price Tracker: History & Drop Alerts](https://chromewebstore.google.com/detail/aboagiigejngfdlickaefgoennnlofpa?utm_source=github&utm_medium=docs&utm_campaign=universal-price-tracker) from the Chrome Web Store.