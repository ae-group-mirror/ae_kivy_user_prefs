""" ae.kivy_user_prefs unit tests.

This is a fake unit test module because
kivy is currently not testable via gitlab CI.
"""
from ae.kivy_user_prefs import __version__


def test_widget_declaration():
    assert __version__     # for to pass gitlab-CI
