from django.urls import re_path

from docs.views import DOCS_DIRHTML, DocsRootView, serve_docs

urlpatterns = []

if not DOCS_DIRHTML:
    urlpatterns += [
        re_path(r"^$", DocsRootView.as_view(permanent=True), name="docs_root"),
    ]

urlpatterns += [
    re_path(r"^(?P<path>.*)$", serve_docs, name="docs_files"),
]
