"""Sphinx configuration for the sphinx-cjk-aware documentation."""

project = "sphinx-cjk-aware"
author = "Yufei Li"
copyright = "2026, Yufei Li"

# English is the source language; `-D language=zh_CN` builds the Chinese
# translation from docs/locales.
language = "en"
locale_dirs = ["locales"]
gettext_compact = False

extensions = [
    "myst_parser",
    "sphinx_cjk_aware",
]

templates_path = ["_templates"]
html_theme = "sphinx_rtd_theme"
html_title = "sphinx-cjk-aware"

html_theme_options = {
    "navigation_depth": 2,
    "collapse_navigation": False,
    "prev_next_buttons_location": "bottom",
    "style_external_links": True,
}

html_static_path = ["_static"]
html_css_files = ["custom.css"]

exclude_patterns = ["_build", "locales"]

myst_enable_extensions = ["colon_fence", "deflist"]
myst_heading_anchors = 3


def add_language_switch(app, pagename, templatename, context, doctree):
    """Link to the same page in the other language build.

    English is built at the output root and Chinese under ``zh_CN/``, so
    the two builds share the same page names and this relative link works
    from either side.
    """
    page = app.builder.get_target_uri(pagename) or "index.html"
    up = "../" * page.count("/")
    if app.config.language == "zh_CN":
        context["switch_url"] = up + "../" + page
        context["switch_label"] = "English"
    else:
        context["switch_url"] = up + "zh_CN/" + page
        context["switch_label"] = "中文"


def setup(app):
    app.connect("html-page-context", add_language_switch)
