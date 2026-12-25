from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import RenameForm, UploadForm
from .models import Document


def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("list")
    return render(request, "registration/signup.html", {"form": form})


def _own_document(request, pk):
    """Other users' documents return 404, so their existence is not revealed."""
    return get_object_or_404(Document, pk=pk, owner=request.user)


@login_required
def document_list(request):
    form = UploadForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        form.instance.owner = request.user
        form.save()
        return redirect("list")
    query = request.GET.get("q", "")
    documents = Document.objects.filter(owner=request.user, title__icontains=query)
    return render(request, "list.html", {"form": form, "documents": documents, "query": query})


@login_required
def view_document(request, pk):
    return FileResponse(_own_document(request, pk).file.open(), content_type="application/pdf")


@login_required
def download_document(request, pk):
    document = _own_document(request, pk)
    return FileResponse(document.file.open(), as_attachment=True, filename=f"{document.title}.pdf")


@login_required
@require_POST
def rename_document(request, pk):
    form = RenameForm(request.POST, instance=_own_document(request, pk))
    if form.is_valid():
        form.save()
    return redirect("list")


@login_required
@require_POST
def delete_document(request, pk):
    document = _own_document(request, pk)
    document.file.delete(save=False)
    document.delete()
    return redirect("list")
