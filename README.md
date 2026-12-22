# Global Leaders dashboard: Yahoo Finance edition

Fund: Caixa Ações Líderes Globais, ISIN `PTCXGUHM0006`. Yahoo symbol `0P0000ZFDE.F`.

## Setup

1. Extract the ZIP and upload **all files** to the root of a GitHub repository. Preserve `.github/workflows/update-prices.yml`.
2. In GitHub, enable **Settings → Pages → Deploy from a branch → main → / (root)**.
3. In **Actions → Update Yahoo Finance fund prices → Run workflow**, trigger the first update.
4. Check that `prices.json` now contains historical daily prices. If the action fails, read its logs. The Yahoo endpoint is unofficial and can reject requests.
5. Open the GitHub Pages URL, then use **Settings** to add your two investments. Your personal transactions remain in browser localStorage, not the public repository.
6. Use **Export JSON** to back up transactions before switching browsers or devices. Import on the new site if necessary.

The scheduled workflow runs weekdays at 20:30 UTC, retrieving up to five years of Yahoo daily closing prices. It uses Yahoo's unofficial chart API, with no key. The script checks symbol, currency, and basic data integrity; it does not guarantee that Yahoo values equal CGD's official NAV. Check one or more prices against CGD before trusting the dashboard. No automatic data appears until the first workflow succeeds.

For accurate returns, use the actual fund units purchased from your CGD statement if available; investment dates can differ from unit allotment dates. Taxes and redemption fees are not included.
