from datetime import date

from django.core.exceptions import ValidationError


def validate_future_date(value):
    hoje = date.today()
    if value < hoje:
        raise ValidationError(
            "A data não pode ser anterior a hoje.",
            code="past_date",
            params={"value": value},
        )

MAX_BANNER_SIZE = 5 * 1024 * 1024


def validate_file_size(value):
    if value.size > MAX_BANNER_SIZE:
        raise ValidationError(
            "Não pode ser maior que 5 mb",
            code="file",
            params={"size": value.size / (1024 * 1024)},
        )