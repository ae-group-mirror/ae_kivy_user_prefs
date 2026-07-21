# THIS FILE IS EXCLUSIVELY MAINTAINED by the project aedev.project_tpls v0.3.82
""" setup of ae namespace package portion kivy_user_prefs: user preferences widgets for your kivy app. """
import pathlib
import sys
from typing import Any
import setuptools


print("SetUp " + __name__ + ": " + sys.executable + str(sys.argv) + f" {sys.path=}")

setup_kwargs: dict[str, Any] = {
    'author': 'AndiEcker',
    'author_email': 'aecker2@gmail.com',
    'classifiers': [
        'Development Status :: 3 - Alpha',
        'Natural Language :: English',
        'Operating System :: OS Independent',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Typing :: Typed',
    ],
    'description': 'ae namespace package portion kivy_user_prefs: user preferences widgets for your kivy app',
    'extras_require': {
        'dev': [
            'aedev_project_tpls',
            'ae_ae',
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
        'docs': [],
        'tests': [
            'anybadge',
            'flake8',
            'mypy',
            'pylint',
            'pytest',
            'pytest-cov',
            'typing',
            'types-setuptools',
        ],
    },
    'install_requires': [
        'ae_base',
        'ae_i18n',
        'ae_core',
        'kivy',
        'ae_gui',
        'ae_kivy',
        'ae_kivy_iterable_displayer',
    ],
    'keywords': [
        'configuration',
        'development',
        'environment',
        'productivity',
    ],
    'license': 'GPL-3.0-or-later',
    'long_description': (pathlib.Path(__file__).parent / 'README.md').read_text(encoding='utf-8'),
    'long_description_content_type': 'text/markdown',
    'name': 'ae_kivy_user_prefs',
    'package_data': {
        '': [
            'user_prefs.kv',
            'img/font_size.png',
            'img/open_user_preferences.png',
            'img/vibration.png',
            'img/light_1/font_size.png',
            'img/light_1/open_user_preferences.png',
            'img/light_1/vibration.png',
        ],
    },
    'packages': [
        'ae.kivy_user_prefs',
        'ae.kivy_user_prefs.img',
        'ae.kivy_user_prefs.img.light_1',
    ],
    'project_urls': {
        'Bug Tracker': 'https://gitlab.com/ae-group/ae_kivy_user_prefs/-/issues',
        'Documentation': 'https://ae.readthedocs.io/en/latest/_autosummary/ae.kivy_user_prefs.html',
        'Repository': 'https://gitlab.com/ae-group/ae_kivy_user_prefs',
        'Source': 'https://ae.readthedocs.io/en/latest/_modules/ae/kivy_user_prefs.html',
    },
    'python_requires': '>=3.12',
    'url': 'https://gitlab.com/ae-group/ae_kivy_user_prefs',
    'version': '0.3.38',
    'zip_safe': False,
}

if __name__ == "__main__":
    setuptools.setup(**setup_kwargs)
    ...
