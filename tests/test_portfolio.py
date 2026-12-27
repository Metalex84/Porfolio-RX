"""Run with: .venv/bin/python -m unittest discover -s tests -v."""

import json
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import urlparse

from portafolio.data import DATA_PATH, Data, Media, data
from portafolio.portafolio import app, index
from portafolio.styles.styles import STYLESHEETS

ROOT = DATA_PATH.parent.parent.parent


def nodes(node):
    yield node
    for child in node.get("children", []):
        yield from nodes(child)


def prop(node, name):
    prefix = f"{name}:"
    for value in node.get("props", []):
        if value.startswith(prefix):
            return json.loads(value[len(prefix):])
    return None


class ContentTests(unittest.TestCase):
    def test_content_validates(self):
        parsed = Data.model_validate_json(DATA_PATH.read_text(encoding="utf-8"))
        self.assertEqual(parsed.name, "Alejandro González")
        self.assertTrue(parsed.headline)
        self.assertTrue(parsed.media.linkedin)

    def test_legacy_linkedin_key_is_supported(self):
        self.assertEqual(Media(likedin="https://example.com").linkedin, "https://example.com")
        self.assertEqual(Media(linkedin="https://example.com").linkedin, "https://example.com")

    def test_selected_projects_have_context_and_sources(self):
        self.assertEqual(len(data.projects), 6)
        cases = [project for project in data.projects if project.challenge]
        self.assertEqual(len(cases), 4)
        self.assertEqual(sum(project.featured for project in cases), 1)
        self.assertEqual(cases[0].title, "Gym Tracker")
        for project in data.projects:
            with self.subTest(project=project.title):
                self.assertTrue(project.description)
                self.assertTrue(project.category)
                self.assertTrue(project.technologies)
                self.assertTrue(project.sources)
                self.assertTrue(project.github.startswith("https://github.com/Metalex84/"))
                if project.challenge:
                    self.assertTrue(project.implementation)
                    self.assertTrue(project.scope)

    def test_local_images_and_styles_exist(self):
        for image in [data.avatar, data.image, *[p.image for p in data.projects if p.image]]:
            with self.subTest(image=image):
                self.assertTrue((ROOT / "assets" / image.lstrip("/")).is_file())
        for project in data.projects:
            if project.image:
                self.assertTrue(project.image_alt)
        for stylesheet in STYLESHEETS:
            if stylesheet.startswith("/"):
                self.assertTrue((ROOT / "assets" / stylesheet.lstrip("/")).is_file())

    def test_external_urls_are_https(self):
        urls = [data.media.github, data.media.linkedin]
        urls += [capability.url for capability in data.capabilities]
        for project in data.projects:
            urls += [project.github, *project.sources]
            if project.url:
                urls.append(project.url)
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(urlparse(url).scheme, "https")
                self.assertTrue(urlparse(url).netloc)

    def test_loading_data_does_not_depend_on_working_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            result = subprocess.run(
                [
                    sys.executable, "-c",
                    f"import sys; sys.path.insert(0, {str(ROOT)!r}); "
                    "from portafolio.data import data; assert data.projects",
                ],
                cwd=directory, capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, 0, result.stderr)


class PageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tree = index().render()
        cls.elements = list(nodes(cls.tree))

    def test_landmarks_and_spanish_language(self):
        self.assertEqual(app.html_lang, "es")
        self.assertEqual(prop(self.tree, "lang"), "es")
        names = [element.get("name", "").strip('"') for element in self.elements]
        for name in ("header", "nav", "main", "footer"):
            self.assertEqual(names.count(name), 1, name)
        headings = [element for element in self.elements if prop(element, "as") == "h1"]
        self.assertEqual(len(headings), 1)

    def test_navigation_targets_exist_and_ids_are_unique(self):
        ids = [prop(element, "id") for element in self.elements if prop(element, "id")]
        self.assertEqual(len(ids), len(set(ids)))
        for element in self.elements:
            target = prop(element, "to") or prop(element, "href")
            if target and target.startswith("#"):
                self.assertIn(target[1:], ids)

    def test_projects_precede_profile_and_contact(self):
        ids = [prop(element, "id") for element in self.elements]
        self.assertLess(ids.index("proyectos"), ids.index("sobre-mi"))
        self.assertLess(ids.index("sobre-mi"), ids.index("contacto"))

    def test_details_are_native_and_images_have_alt_text(self):
        details = [
            element for element in self.elements
            if element.get("name", "").strip('"') == "details"
        ]
        self.assertEqual(len(details), 4)
        for element in self.elements:
            if prop(element, "src"):
                self.assertTrue(prop(element, "alt"))

    def test_no_cv_links_or_empty_destinations(self):
        for element in self.elements:
            for name in ("to", "href"):
                destination = prop(element, name)
                if destination is not None:
                    self.assertTrue(destination)
                    self.assertNotIn("CV_", destination)
                    self.assertNotEqual(destination, "#")


if __name__ == "__main__":
    unittest.main()
