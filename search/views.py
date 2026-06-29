from django.shortcuts import render

from .forms import DocumentForm
from .models import ChatHistory

from ai_engine.loader import read_pdf
from ai_engine.splitter import split_text
from ai_engine.embeddings import create_embeddings
from ai_engine.vector_store import store_embeddings, clear_collection
from ai_engine.bm25 import build_bm25
from ai_engine.hybrid_search import hybrid_search


def home(request):

    form = DocumentForm()

    message = ""

    if request.method == "POST":

        # ==========================
        # Upload PDF
        # ==========================
        if "file" in request.FILES:

            clear_collection()

            form = DocumentForm(request.POST, request.FILES)

            if form.is_valid():

                document = form.save()

                text = read_pdf(document.file.path)

                chunks = split_text(text)

                embeddings = create_embeddings(chunks)

                store_embeddings(chunks, embeddings)

                build_bm25(chunks)

                message = "✅ PDF Indexed Successfully"

        # ==========================
        # Ask Question
        # ==========================
        elif "query" in request.POST:

            query = request.POST.get("query")

            answer = hybrid_search(query)

            ChatHistory.objects.create(
                question=query,
                answer=answer
            )

    chats = ChatHistory.objects.all()

    return render(
        request,
        "home.html",
        {
            "form": form,
            "message": message,
            "chats": chats,
        },
    )