"""python3 -m unittest"""

import unittest
from unittest.mock import Mock

from update import order, update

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
    def test_canary_follows_the_feed_through_migration_and_later_releases(self):
        text = CASK
        for number, tag in [(9, "canary"), (10, "canary-0.1.0-10"), (11, "canary-0.1.0-11")]:
            version = f"0.1.0-canary.{number}"
            name = f"jolt-{version}-macos-aarch64.tar.gz"
            url = f"https://github.com/jolteditor/jolt/releases/download/{tag}/{name}"
            feed = {"version": version, "channel": "canary",
                    "files": {"macos-aarch64": {"url": url, "sha256": f"hash of {name}"}}}
            files = Mock(side_effect=release(name, "jolt-0.1.0-canary.99-macos-aarch64.tar.gz"))
            text, picked = update(text, files, lambda repo: feed)
            files.assert_called_once_with("jolteditor/jolt", tag)
            self.assertEqual(picked, version)
            self.assertIn(url, text.replace("#{version}", version))
            self.assertIn(f'sha256 "hash of {name}"', text)
            self.assertEqual(update(text, files, lambda repo: feed)[0], text)
            feed["files"]["macos-aarch64"]["sha256"] = "wrong"
            with self.assertRaises(ValueError):
                update(text, files, lambda repo: feed)

    def test_canary_order(self):
        versions = ["0.1.0-canary.9", "0.1.0-canary.10", "0.1.0", "0.2.0-canary.3"]
        self.assertEqual(sorted(reversed(versions), key=order), versions)

    def test_several_files_have_a_hash_each(self):
        text, version = update(FORMULA, release("hangar-1.3.0-macos-aarch64.tar.gz", "hangar-1.3.0-linux-x86_64.tar.gz"))
        self.assertEqual(version, "1.3.0")
        self.assertLess(text.index("hash of hangar-1.3.0-macos-aarch64.tar.gz"), text.index("hash of hangar-1.3.0-linux-x86_64.tar.gz"))

    def test_a_version_waits_for_all_its_files(self):
        with self.assertRaises(ValueError):
            update(FORMULA, release("hangar-1.3.0-macos-aarch64.tar.gz"))
        with self.assertRaises(ValueError):
            update(FORMULA, lambda repository, tag: None)


if __name__ == "__main__":
    unittest.main()
