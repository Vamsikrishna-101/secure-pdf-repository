from django import forms

from .models import Document

MAX_BYTES = 10 * 1024 * 1024


class UploadForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["title", "file"]

    def clean_file(self):
        upload = self.cleaned_data["file"]
        if upload.size > MAX_BYTES:
            raise forms.ValidationError("File is larger than 10 MB.")
        header = upload.read(5)
        upload.seek(0)
        if not upload.name.lower().endswith(".pdf") or header != b"%PDF-":
            raise forms.ValidationError("Only PDF files are allowed.")
        return upload


class RenameForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["title"]
