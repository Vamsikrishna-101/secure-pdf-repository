import shutil
import tempfile

from django.contrib.auth.models import User
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Document

MEDIA = tempfile.mkdtemp()


@override_settings(MEDIA_ROOT=MEDIA)
class DocumentTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(MEDIA, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.owner = User.objects.create_user("owner", password="x")
        self.other = User.objects.create_user("other", password="x")
        self.client.force_login(self.owner)

    def upload(self, name="a.pdf", content=b"%PDF-1.4 test"):
        return self.client.post(reverse("list"), {"title": "Notes", "file": SimpleUploadedFile(name, content)})

    def test_upload_and_view(self):
        self.upload()
        document = Document.objects.get()
        self.assertEqual(document.owner, self.owner)
        self.assertEqual(self.client.get(reverse("view", args=[document.pk])).status_code, 200)

    def test_rejects_fake_pdf(self):
        self.upload(content=b"not a pdf")
        self.assertEqual(Document.objects.count(), 0)

    def test_other_user_cannot_access(self):
        self.upload()
        pk = Document.objects.get().pk
        self.client.force_login(self.other)
        for name in ("view", "download"):
            self.assertEqual(self.client.get(reverse(name, args=[pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("delete", args=[pk])).status_code, 404)
        self.assertEqual(Document.objects.count(), 1)

    def test_rename_and_delete(self):
        self.upload()
        pk = Document.objects.get().pk
        self.client.post(reverse("rename", args=[pk]), {"title": "New"})
        self.assertEqual(Document.objects.get().title, "New")
        self.client.post(reverse("delete", args=[pk]))
        self.assertEqual(Document.objects.count(), 0)

    def test_login_required(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse("list")).status_code, 302)
