from django import forms

from .models import Report, Comment, State, LGA


# ==================================================
# REPORT FORM
# ==================================================

class ReportForm(forms.ModelForm):

    # ----------------------------------------
    # STATE
    # ----------------------------------------

    state = forms.ModelChoiceField(
        queryset=State.objects.all().order_by("name"),
        empty_label="Select State",
        widget=forms.Select(
            attrs={
                "class": "form-select",
                "id": "id_state",
            }
        )
    )

    # ----------------------------------------
    # LGA
    # ----------------------------------------

    lga = forms.ModelChoiceField(
        queryset=LGA.objects.none(),
        empty_label="Select LGA",
        widget=forms.Select(
            attrs={
                "class": "form-select",
                "id": "id_lga",
            }
        )
    )

    # ----------------------------------------
    # MODEL FORM
    # ----------------------------------------

    class Meta:
        model = Report

        fields = [
            "title",
            "description",
            "category",
            "image",
            "state",
            "lga",
            "latitude",
            "longitude",
            "location_name",
            "priority",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Example: Large pothole on Aba Road",
                }
            ),

            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 5,
                    "placeholder": "Describe the issue...",
                }
            ),

            "category": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

            "image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                }
            ),

            "latitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "any",
                    "readonly": True,
                }
            ),

            "longitude": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "any",
                    "readonly": True,
                }
            ),

            "location_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Example: Near Main Market",
                }
            ),

            "priority": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),
        }

    # ----------------------------------------
    # INITIALIZE FORM
    # ----------------------------------------

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        # ------------------------------------
        # Filter LGA based on selected State
        # ------------------------------------

        if "state" in self.data:

            try:

                state_id = int(self.data.get("state"))

                self.fields["lga"].queryset = (
                    LGA.objects
                    .filter(state_id=state_id)
                    .order_by("name")
                )

            except (TypeError, ValueError):

                self.fields["lga"].queryset = LGA.objects.none()

        elif self.instance and self.instance.pk:

            self.fields["lga"].queryset = (
                LGA.objects
                .filter(state=self.instance.state)
                .order_by("name")
            )


# ==================================================
# COMMENT FORM
# ==================================================

class CommentForm(forms.ModelForm):

    class Meta:
        model = Comment

        fields = ["message"]

        widgets = {
            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Write your comment...",
                }
            )
        }

    def clean_message(self):

        message = self.cleaned_data["message"].strip()

        if not message:

            raise forms.ValidationError(
                "Comment cannot be empty."
            )

        return message