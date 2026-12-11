"""Guard: no cask splices a staged path into an inline `sh -c` command string.

`{{staged_path}}` is substituted textually, so a path with a quote or a space
in it changes what the shell runs. Pass it as a positional argument instead
(`args: ["-c", 'cmd "$1"', "--", "{{staged_path}}/file"]`).
"""

import re
import unittest
from pathlib import Path

CASKS = Path(__file__).resolve().parents[2] / "Casks"

# `"-c", "<inline command>"` as a plain string literal; heredocs (<<~SH) and
# single-quoted commands that read "$1" are not matched.
INLINE_SHELL = re.compile(r'"-[a-z]*c",\s*"((?:[^"\\]|\\.)*)"')


def inline_shell_commands(text):
    return [m.group(1) for m in INLINE_SHELL.finditer(text)]


def offending(text):
    return [cmd for cmd in inline_shell_commands(text) if "{{" in cmd]


class DetectorTest(unittest.TestCase):
    def test_flags_staged_path_inside_inline_command(self):
        bad = """run "sh", args: ["-c", "rpm2cpio '{{staged_path}}/a.rpm' | cpio -idm"]"""
        self.assertEqual(offending(bad), ["rpm2cpio '{{staged_path}}/a.rpm' | cpio -idm"])

    def test_flags_combined_flag_form(self):
        bad = 'run "/bin/sh", args: ["-eu", "-c", "cat {{staged_path}}/x"]'
        self.assertEqual(len(offending(bad)), 1)

    def test_allows_positional_argument(self):
        good = """run "sh", args: ["-c", 'rpm2cpio "$1" | cpio -idm', "--", "{{staged_path}}/a.rpm"]"""
        self.assertEqual(offending(good), [])


class CaskInlineShellTest(unittest.TestCase):
    def test_no_cask_interpolates_placeholders_into_inline_shell(self):
        casks = sorted(CASKS.glob("*.rb"))
        self.assertTrue(casks, "no casks found under Casks/")
        bad = {
            cask.name: offending(cask.read_text())
            for cask in casks
            if offending(cask.read_text())
        }
        self.assertEqual(bad, {})


if __name__ == "__main__":
    unittest.main()
