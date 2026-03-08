from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo import _


class ResBank(models.Model):
    _inherit = "res.bank"

    l10n_ec_bank_code = fields.Char(
        string="Codigo bancario Ecuador",
        index=True,
        help="Codigo local de institucion financiera usado en Ecuador.",
    )

    def _is_ec_country_value(self, country_value):
        if not country_value:
            return False
        country = self.env["res.country"]
        if isinstance(country_value, int):
            country = country.browse(country_value)
        elif isinstance(country_value, str):
            country = country.search(
                ["|", ("code", "=", country_value), ("name", "=", country_value)],
                limit=1,
            )
        return bool(country and country.code == "EC")

    def _normalize_ec_bank_code_vals(self, vals):
        bic = vals.get("bic")
        if not bic or not isinstance(bic, str):
            return vals
        bic = bic.strip()
        if not bic or len(bic) in (8, 11) or not bic.isdigit():
            vals["bic"] = bic
            return vals

        country_value = vals.get("country")
        is_ec = self._is_ec_country_value(country_value)
        if not is_ec and not country_value and self.country and len(self) == 1:
            is_ec = self.country.code == "EC"
        if not is_ec:
            vals["bic"] = bic
            return vals

        vals.setdefault("l10n_ec_bank_code", bic)
        return vals

    @api.model_create_multi
    def create(self, vals_list):
        vals_list = [self._normalize_ec_bank_code_vals(dict(vals)) for vals in vals_list]
        return super().create(vals_list)

    def write(self, vals):
        vals = self._normalize_ec_bank_code_vals(dict(vals))
        return super().write(vals)

    @api.constrains("bic")
    def check_bic_length(self):
        for bank in self:
            if not bank.bic:
                continue
            if len(bank.bic) in (8, 11):
                continue
            if bank.country.code == "EC" and bank.bic.isdigit():
                if not bank.l10n_ec_bank_code:
                    bank.l10n_ec_bank_code = bank.bic
                continue
            raise ValidationError(
                _(
                    "A valid BIC contains 8 or 11 characters. The BIC '%(bic)s' "
                    "contains %(num)d characters, so it is not valid.",
                    bic=bank.bic,
                    num=len(bank.bic),
                )
            )
