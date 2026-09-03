from django import forms
from .constants.presets import ESTADOS_PRESET


ESTADOS_CHOICES = [
    (estado, estado)
    for estado in ESTADOS_PRESET.keys()
]


class ProcessarXMLForm(forms.Form):

    arquivo = forms.FileField(
        label="Arquivo XML",
        widget=forms.FileInput(
            attrs={
                "class": "form-control",
                "accept": ".xml"
            }
        )
    )

    nf = forms.CharField(
        label="Número da NF",
        max_length=9,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "000000001"
            }
        )
    )

    preset = forms.ChoiceField(
        label="Estado",
        choices=ESTADOS_CHOICES,
        widget=forms.Select(
            attrs={
                "class": "form-select",
                "id": "id_preset"
            }
        )
    )

    CNPJ = forms.CharField(
        label="CNPJ",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_CNPJ"
            }
        )
    )

    IE = forms.CharField(
        label="IE",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_IE"
            }
        )
    )

    xNome = forms.CharField(
        label="Razão Social",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_xNome"
            }
        )
    )

    xLgr = forms.CharField(
        label="Logradouro",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_xLgr"
            }
        )
    )

    nro = forms.CharField(
        label="Número",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_nro"
            }
        )
    )

    xCpl = forms.CharField(
        label="Complemento",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_xCpl"
            }
        )
    )

    xBairro = forms.CharField(
        label="Bairro",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_xBairro"
            }
        )
    )

    cMun = forms.CharField(
        label="Código Município",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_cMun"
            }
        )
    )

    xMun = forms.CharField(
        label="Município",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_xMun"
            }
        )
    )

    CEP = forms.CharField(
        label="CEP",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_CEP"
            }
        )
    )

    UF = forms.CharField(
        label="UF",
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "id_UF"
            }
        )
    )

    cobilling = forms.BooleanField(
        label="Possui consumo cobilling?",
        required=False,
        widget=forms.CheckboxInput(
            attrs={
                "class": "form-check-input",
                "id": "id_cobilling"
            }
        )
    )