{
    "name": "Ecuador Bank Code Compatibility",
    "version": "17.0.1.1.0",
    "summary": "Preserve Ecuadorian local bank codes without storing them as BIC/SWIFT",
    "author": "OpenLab Ecuador",
    "license": "AGPL-3",
    "category": "Accounting/Localizations",
    "depends": [
        "l10n_ec",
        "account_payment_order",
    ],
    "data": [
        "data/res.bank.csv",
        "views/res_bank_views.xml",
    ],
    "installable": True,
    "auto_install": True,
    "application": False,
}
