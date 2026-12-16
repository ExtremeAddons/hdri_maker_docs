# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information


project = 'HDRi Maker'

import os, sys
from datetime import date

sys.path.insert(0, os.path.abspath('../..'))

# Inseriamo il percorso al file conf.py:
sys.path.append(os.path.relpath(os.path.dirname(__file__)))


# Use functions to set dynamic metadata during Sphinx build (no try/except per project rules)
copyright = f'{date.today().year}, Extreme Addons - VAT: IT03746390123'
author = 'Andrew_D'
release = "3.1.101"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

from convert_json_updates_to_rst import update_changelog

update_changelog()


def replace_youtube_iframes():
    import html
    import re
    import requests

    docs_dir = os.path.dirname(os.path.abspath(__file__))
    youtube_dir = os.path.join(docs_dir, "_static", "_images", "youtube")
    os.makedirs(youtube_dir, exist_ok=True)

    iframe_pattern = re.compile(
        r'<iframe\b[^>]*?src=["\']https?://(?:www\.)?(?:youtube\.com|youtube-nocookie\.com)/embed/([^"\'?&/\s]+)[^"\']*["\'][^>]*?>\s*</iframe>',
        re.IGNORECASE | re.DOTALL,
    )
    title_pattern = re.compile(r'title=["\']([^"\']+)["\']', re.IGNORECASE)
    skip_dirs = {"_build", "_static", "_templates", "_themes", ".git"}

    for root, dirs, files in os.walk(docs_dir):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for filename in files:
            if not filename.endswith(".rst"):
                continue

            rst_path = os.path.join(root, filename)
            with open(rst_path, "r", encoding="utf-8") as f:
                content = f.read()

            if not iframe_pattern.search(content):
                continue

            rel_dir = os.path.relpath(root, docs_dir)
            depth = 0 if rel_dir == "." else len(rel_dir.split(os.sep))
            static_prefix = "../" * depth

            def _build_preview(match):
                video_id = match.group(1)
                thumb_path = os.path.join(youtube_dir, f"{video_id}.jpg")

                if not os.path.exists(thumb_path):
                    for quality in ("maxresdefault.jpg", "hqdefault.jpg"):
                        thumb_url = f"https://img.youtube.com/vi/{video_id}/{quality}"
                        response = requests.get(thumb_url, timeout=15)
                        if response.status_code == 200 and response.content:
                            with open(thumb_path, "wb") as img_file:
                                img_file.write(response.content)
                            break

                title_match = title_pattern.search(match.group(0))
                video_title = html.escape(title_match.group(1)) if title_match else "YouTube video tutorial"
                img_src = f"{static_prefix}_static/_images/youtube/{video_id}.jpg"
                yt_url = f"https://www.youtube.com/watch?v={video_id}"

                return (
                    f'<a href="{yt_url}" target="_blank" rel="noopener noreferrer" title="{video_title}" '
                    f'style="position:relative;display:inline-block;max-width:100%;width:560px;text-decoration:none;">'
                    f'<img src="{img_src}" alt="{video_title}" '
                    f'style="display:block;width:100%;height:auto;border-radius:6px;">'
                    f'<span style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);'
                    f'width:68px;height:48px;background:rgba(205,32,31,0.9);border-radius:12px;'
                    f'display:flex;align-items:center;justify-content:center;">'
                    f'<span style="width:0;height:0;border-style:solid;border-width:10px 0 10px 18px;'
                    f'border-color:transparent transparent transparent #ffffff;margin-left:3px;"></span>'
                    f'</span></a>'
                )

            new_content = iframe_pattern.sub(_build_preview, content)
            if new_content != content:
                with open(rst_path, "w", encoding="utf-8") as f:
                    f.write(new_content)


replace_youtube_iframes()

extensions = ['sphinx_rtd_theme']

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"

os.path.join(os.path.relpath(os.path.dirname(__file__)), "docs", "_static", "_images", "logos",
"exa_logo_orange_512.png")


html_theme_path = ["_themes", ]

html_static_path = ['_static']

html_css_files = [
    'css/custom.css',
                  ]

html_favicon = "extreme_addons_blue_32.ico"

# html_logo = os.path.join(html_static_path[0], "_images", "logos", "exa_logo_orange_512.png")
