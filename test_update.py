"""python3 -m unittest"""

import unittest

from update import update

CASK = '''cask "jolt-canary" do
  version "0.1.0-canary.8"
  sha256 "old"

  url "https://github.com/jolteditor/jolt/releases/download/canary/jolt-#{version}-macos-aarch64.tar.gz"
end
'''
FORMULA = '''class Hangar < Formula
  version "1.2.0"

  on_macos do
    url "https://github.com/jolteditor/hangar/releases/download/v#{version}/hangar-#{version}-macos-aarch64.tar.gz"
    sha256 "old"
  end
  on_linux do
    url "https://github.com/jolteditor/hangar/releases/download/v#{version}/hangar-#{version}-linux-x86_64.tar.gz"
    sha256 "old"
  end
end
'''


def release(*names):
    return lambda repository, tag: {name: f"sha256:hash of {name}" for name in names}


class Update(unittest.TestCase):
    def test_canary_ten_comes_after_nine(self):
        files = release(*(f"jolt-0.1.0-canary.{number}-macos-aarch64.{end}" for number in (9, 10) for end in ("tar.gz", "dmg")))
        text, version = update(CASK, files)
        self.assertEqual(version, "0.1.0-canary.10")
        self.assertIn('version "0.1.0-canary.10"', text)
        self.assertIn('sha256 "hash of jolt-0.1.0-canary.10-macos-aarch64.tar.gz"', text)
        self.assertEqual(update(text, files)[0], text)

    def test_the_next_version_comes_after_all_canaries_of_the_last(self):
        files = release("jolt-0.1.0-canary.90-macos-aarch64.tar.gz", "jolt-0.2.0-canary.3-macos-aarch64.tar.gz")
        self.assertEqual(update(CASK, files)[1], "0.2.0-canary.3")

    def test_several_files_have_a_hash_each(self):
        text, version = update(FORMULA, release("hangar-1.3.0-macos-aarch64.tar.gz", "hangar-1.3.0-linux-x86_64.tar.gz"))
        self.assertEqual(version, "1.3.0")
        self.assertLess(text.index("hash of hangar-1.3.0-macos-aarch64.tar.gz"), text.index("hash of hangar-1.3.0-linux-x86_64.tar.gz"))

    def test_a_version_waits_for_all_its_files(self):
        with self.assertRaises(ValueError):
            update(FORMULA, release("hangar-1.3.0-macos-aarch64.tar.gz"))
        with self.assertRaises(ValueError):
            update(CASK, lambda repository, tag: None)


if __name__ == "__main__":
    unittest.main()
