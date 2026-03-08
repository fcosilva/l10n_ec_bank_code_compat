# l10n_ec_bank_code_compat

Compatibilidad para codigos bancarios locales de Ecuador en Odoo 17.

## Objetivo

Permitir trabajar con codigos locales ecuatorianos en `res.bank` sin forzar su uso como BIC/SWIFT.

## Comportamiento

- Agrega el campo `l10n_ec_bank_code` en `res.bank`.
- Precarga `l10n_ec_bank_code` para bancos de Ecuador usando:
  - `odoo-17/addons/l10n_ec/data/res.bank.csv`
- Mantiene el valor existente del campo `bic`.
- No limpia ni sobreescribe `bic` durante la precarga del CSV.

## Archivos clave

- `models/res_bank.py`
- `views/res_bank_views.xml`
- `data/res.bank.csv`

## Nota operativa

Para aplicar cambios de datos en una base existente:

```bash
docker-compose run --rm web-dev odoo -d openlab-dev -u l10n_ec_bank_code_compat --stop-after-init
```

## Licencia

Este modulo se distribuye bajo licencia `AGPL-3`. Ver archivo `LICENSE`.
