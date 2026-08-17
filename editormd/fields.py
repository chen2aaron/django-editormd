from django import forms
from .widgets import EditorMdWidget

_original_editor_md_render = EditorMdWidget.render


def _render_with_renderer(self, name, value, attrs=None, renderer=None):
    return _original_editor_md_render(self, name, value, attrs)


EditorMdWidget.render = _render_with_renderer


class EditorMdFormField(forms.CharField):
    def __init__(self, *args, **kwargs):
        super(EditorMdFormField, self).__init__(*args, **kwargs)
        self.widget = EditorMdWidget()
