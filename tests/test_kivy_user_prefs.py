""" ae.kivy_user_prefs unit tests.

This is a minimal unit test module with incomplete coverage because kivy is currently not testable via gitlab CI.
"""
import os

from ae.kivy_user_prefs import __version__, __file__ as usr_prefs_file
from ae.i18n import TRANSLATIONS_PATHS

def test_import_basics():  # for to pass gitlab-CI
    assert __version__


def test_translation_texts_import():
    assert os.path.join(os.path.dirname(usr_prefs_file), 'loc') in TRANSLATIONS_PATHS
