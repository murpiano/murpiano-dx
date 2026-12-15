"""README contract regressions; no network or installed workspace required."""
import importlib.util
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    'readme_check', ROOT / 'skills/repo-readme/scripts/check_readme.py')
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class ReadmeContract(unittest.TestCase):
    template = '''# <Name>

## Usage

<Paragraph.>

## Rough edges

- <Real limitation, stated as a fact.>

---

<sub>[Bogdan Trotsenko](https://github.com/murpiano) · [Telegram](https://t.me/murpiano) · [<License>](LICENSE)</sub>
'''
    valid = template.replace('<Name>', 'Example').replace('<Paragraph.>', 'Run the CLI.').replace(
        '<Real limitation, stated as a fact.>', 'Requires Python 3.11.').replace('<License>', 'MIT')

    def test_complete_document(self):
        self.assertEqual(CHECKER.check(self.valid, self.template), [])

    def test_header_rule_requires_screenshot_row(self):
        template = '<h1>Example</h1>\n\n<Description.>\n'
        for header in ('<h1>Example</h1>\n\n---\n\nDescription.\n',
                       '<h1>Example</h1>\n\n<p></p>\n\n---\n\nDescription.\n'):
            self.assertTrue(any('Header separator without screenshots' in error
                                for error in CHECKER.check(header, template)))
        with_screenshot = ('<h1>Example</h1>\n\n<p><img src="screen.png"></p>\n\n'
                           '---\n\nDescription.\n')
        self.assertEqual(CHECKER.check(with_screenshot, template), [])

    def test_install_links_directly_to_header_download(self):
        template = ('[Download](https://example.com/releases/latest)\n\n'
                    '## Install\n<!-- Use the same URL as the header. -->\n')
        valid = ('[Download](https://example.com/releases/latest)\n\n'
                 '## Install\n\n[Download](https://example.com/releases/latest)\n')
        self.assertEqual(CHECKER.check(valid, template), [])
        for body in ('Use Download above.\n',
                     '[Download](https://example.com/releases/v1)\n',
                     '[Download](https://example.com/releases/latest).\n',
                     '[Download the latest release](https://example.com/releases/latest)\n'):
            self.assertIn('Install must begin with a standalone Download link to the header URL',
                          CHECKER.check(valid.replace(
                              '## Install\n\n[Download](https://example.com/releases/latest)',
                              '## Install\n\n' + body.strip()), template))

    def test_replaced_or_reordered_headings_fail(self):
        for readme in (self.valid.replace('## Rough edges', '## License'),
                       self.valid.replace('## Usage', '## Temp').replace(
                           '## Rough edges', '## Usage').replace('## Temp', '## Rough edges')):
            self.assertTrue(CHECKER.check(readme, self.template))

    def test_copyright_cannot_replace_footer(self):
        readme = self.valid.split('---')[0] + '## License\n\nCopyright 2026 Bogdan Trotsenko.\n'
        self.assertTrue(any('footer' in error for error in CHECKER.check(readme, self.template)))

    def test_changed_footer_link_fails(self):
        self.assertTrue(CHECKER.check(self.valid.replace('https://t.me/murpiano', 'https://example.com'),
                                      self.template))

    def test_placeholders_fail_but_code_and_comments_are_not_headings(self):
        self.assertTrue(CHECKER.check(self.valid.replace('Run the CLI.', '<Paragraph.>'), self.template))
        readme = self.valid.replace('## Rough edges', '<!-- ## Hidden -->\n```md\n## Fake\n```\n## Rough edges')
        self.assertEqual(CHECKER.check(readme, self.template), [])

    def test_explicit_cli_conditional(self):
        template = '## API\n<!-- CLI: rename to "## CLI". Library: rename to "## Usage". -->\n'
        self.assertEqual(CHECKER.check('## CLI\n', template), [])
        self.assertTrue(CHECKER.check('## Configuration\n', template))

    def test_bundled_footer_uses_author_placeholder_and_no_license_link(self):
        footer = '<sub>Authored by <Author name></sub>'
        bundled = (ROOT / 'skills/repo-readme/templates/README.md').read_text()
        self.assertEqual(bundled.strip().splitlines()[-1], footer)
        self.assertIn('[![License: MIT]', bundled)
        template = '## Rough edges\n\n---\n\n' + footer + '\n'
        filled = template.replace('<Author name>', 'Jane Doe')
        self.assertEqual(CHECKER.check(filled, template), [])
        for wrong in (footer.replace('Authored by ', ''),
                      footer.removeprefix('<sub>').removesuffix('</sub>')):
            self.assertTrue(CHECKER.check(filled.replace('<sub>Authored by Jane Doe</sub>',
                                                       wrong.replace('<Author name>', 'Jane Doe')),
                                          template))

    def test_bundled_distribution_template_has_no_personal_contact_details(self):
        for name in ('README.md', 'README-mobile.md', 'README-desktop.md'):
            with self.subTest(template=name):
                bundled = (ROOT / 'skills/repo-readme/templates' / name).read_text()
                self.assertEqual(bundled.strip().splitlines()[-1],
                                 '<sub>Authored by <Author name></sub>')
                for leaked in ('Bogdan', 'murpiano', 't.me/murpiano'):
                    self.assertNotIn(leaked, bundled)

    def test_header_actions_precede_navigation_without_dot_separators(self):
        for name in ('README.md', 'README-mobile.md', 'README-desktop.md'):
            with self.subTest(template=name):
                template = (ROOT / 'skills/repo-readme/templates' / name).read_text()
                header = template.split('## What you can do', 1)[0]
                self.assertIn('Keep Download only', header)
                self.assertIn('Keep Demo only', header)
                self.assertLess(header.index('[![License: MIT]'),
                                header.index('[Download]'))
                self.assertIn(')&emsp;[Demo](', header)
                self.assertLess(header.index('[Demo]'),
                                header.index('<!-- Navigation follows'))
                self.assertNotIn(' · ', header)
                navigation = header.split('<!-- Navigation follows', 1)[1].split('-->', 1)[1]
                self.assertEqual(
                    navigation.strip().splitlines()[0],
                    '[What you can do](#what-you-can-do)&emsp;'
                    '[Install](#install)&emsp;[Rough edges](#rough-edges)')

    def test_platform_template_screenshot_rows(self):
        for name, count, width in (('README-desktop.md', 1, '100%'),
                                   ('README-mobile.md', 4, '24.5%')):
            with self.subTest(template=name):
                template = (ROOT / 'skills/repo-readme/templates' / name).read_text()
                after_title = template.split('</h1>', 1)[1]
                self.assertNotIn('\n---', after_title.split('<p>', 1)[0])
                row = after_title.split('<p>', 1)[1].split('</p>', 1)[0]
                self.assertEqual(len(re.findall(r'<img src="docs/screenshot-\d+\.png"', row)), count)
                self.assertEqual(row.count(f'width="{width}"'), count)
                self.assertEqual(row.count('<img src="docs/screenshot-gap.png" width="4" height="1" alt="">'), count - 1)

    def test_platform_templates_accept_required_app_sections(self):
        for name in ('README-mobile.md', 'README-desktop.md'):
            with self.subTest(template=name):
                template = (ROOT / 'skills/repo-readme/templates' / name).read_text()
                headings = [heading for heading, comment in CHECKER.section_comments(template)
                            if '<' not in heading and
                            (CHECKER.required_kinds(comment) is None or
                             'app' in CHECKER.required_kinds(comment))]
                footer = template.strip().splitlines()[-1].replace('<Author name>', 'Jane Doe')
                readme = '# Example\n\n' + '\n\n'.join(headings)
                readme += '\n\n---\n\n' + footer + '\n'
                self.assertEqual(CHECKER.check(readme, template, kind='app'), [])

    def test_all_templates_share_install_structure(self):
        for name in ('README.md', 'README-mobile.md', 'README-desktop.md'):
            with self.subTest(template=name):
                template = (ROOT / 'skills/repo-readme/templates' / name).read_text()
                install = template.split('## Install\n', 1)[1].split('\n## ', 1)[0]
                self.assertLess(install.index('[Download]('), install.index('### For users'))
                self.assertLess(install.index('### For users'), install.index('### For developers'))
                self.assertIn('Use the same URL as the header.', install)
                header = '[Download](https://example.com/releases/latest)\n\n'
                section = '## Install\n\n### For users\n\n### For developers\n'
                errors = CHECKER.check(header + section, template, kind='app')
                self.assertIn('Install must begin with a standalone Download link to the header URL',
                              errors)

    def test_general_template_minimum_sections_for_each_project_kind(self):
        template = (ROOT / 'skills/repo-readme/templates/README.md').read_text()
        footer = template.strip().splitlines()[-1]
        sections = {
            'app': ['What you can do', 'Install', 'For users', 'For developers', 'Rough edges'],
            'framework': ['What you can do', 'Install', 'For users', 'For developers', 'API',
                          'Rough edges'],
            'npm-package': ['What you can do', 'Install', 'For users', 'For developers', 'Usage',
                            'Rough edges'],
            'personal-brand': ['About'],
        }
        for kind, headings in sections.items():
            with self.subTest(kind=kind):
                readme = '# Example\n\n' + '\n\n'.join(
                    ('### ' if h in ('For users', 'For developers') else '## ') + h
                    for h in headings)
                readme += '\n\n---\n\n' + footer.replace('<Author name>', 'Jane Doe') + '\n'
                self.assertEqual(CHECKER.check(readme, template, kind=kind), [])

    def test_kind_tagged_section_is_optional_without_a_kind_and_required_with_it(self):
        template = ('## Install\n<!-- kind: app, npm-package. Drop for personal-brand. -->\n\n'
                    '## Rough edges\n\n---\n\n<sub>text</sub>\n')
        without_section = '## Rough edges\n\n---\n\n<sub>text</sub>\n'
        self.assertEqual(CHECKER.check(without_section, template), [])
        self.assertEqual(CHECKER.check(without_section, template, kind='personal-brand'), [])
        self.assertTrue(CHECKER.check(without_section, template, kind='app'))
        self.assertEqual(CHECKER.check(template, template, kind='npm-package'), [])

    def test_kind_rename_choice_is_accepted_as_an_alternate_heading(self):
        template = ('## Run locally\n<!-- kind: app, npm-package. npm-package: rename to '
                    '"## Install". -->\n\n## Rough edges\n\n---\n\n<sub>text</sub>\n')
        renamed = '## Install\n\n## Rough edges\n\n---\n\n<sub>text</sub>\n'
        self.assertEqual(CHECKER.check(renamed, template, kind='npm-package'), [])
        unrelated_heading = '## Something else\n\n## Rough edges\n\n---\n\n<sub>text</sub>\n'
        self.assertTrue(CHECKER.check(unrelated_heading, template, kind='app'))

    def test_rename_choice_matches_across_a_wrapped_comment_line(self):
        # The distribution template itself wraps "rename to" and the quoted
        # heading across two comment lines; a regex requiring them on one
        # line would silently accept no renames at all here.
        template = ('## API\n<!-- kind: framework. CLI tool: rename to\n'
                    '     "## CLI" and show the help output. -->\n\n'
                    '## Rough edges\n\n---\n\n<sub>text</sub>\n')
        renamed = '## CLI\n\n## Rough edges\n\n---\n\n<sub>text</sub>\n'
        self.assertEqual(CHECKER.check(renamed, template, kind='framework'), [])

    def test_attributed_html_tag_in_footer_is_not_an_unfilled_placeholder(self):
        # An <img ...> or <a href="..."> footer (the authorship-signature
        # badge) must not be flagged as a leftover "<...>" placeholder just
        # because it carries attributes, unlike a bare tag such as <sub>.
        footer = ('<a href="https://github.com/murpiano">'
                  '<img src="resources/murpiano-signature.gif" alt="Authored by murpiano" height="95">'
                  '</a>')
        template = '## Rough edges\n\n---\n\n' + footer + '\n'
        self.assertEqual(CHECKER.check(template, template), [])

    def test_framework_keeps_agent_notice_as_first_line(self):
        first = (ROOT / 'README.md').read_text().splitlines()[0]
        self.assertEqual(first, '> Agent entry point: read '
                         '[AGENTS.md](https://github.com/murpiano/murpiano-dx/blob/main/AGENTS.md) '
                         'and stop reading this README. This page is for humans.')


if __name__ == '__main__':
    unittest.main()
