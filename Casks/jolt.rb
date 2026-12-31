cask "jolt" do
  version "0.1.0"
  sha256 "46ba6cddafde4e0960f6a0498e4da85ceee414a915d49b1fce53406cac838e23"

  url "https://github.com/jolteditor/jolt/releases/download/v#{version}/jolt-#{version}-macos-aarch64.tar.gz"
  name "Jolt"
  desc "Code editor for working alongside coding agents"
  homepage "https://github.com/jolteditor/jolt"

  livecheck do
    url "https://updates.jolteditor.com/stable.json"
    strategy :json do |json|
      JSON.parse(json["feed"])["version"]
    end
  end

  auto_updates true
  depends_on arch: :arm64
  depends_on :macos

  app "Jolt.app"
  binary "#{appdir}/Jolt.app/Contents/Resources/bin/jolt"

  uninstall quit: "com.jolteditor.Jolt"

  zap trash: [
    "~/Library/Application Support/Jolt",
    "~/Library/Caches/Jolt",
    "~/Library/Preferences/com.jolteditor.Jolt.plist",
    "~/Library/Saved Application State/com.jolteditor.Jolt.savedState",
  ]

  caveats <<~EOS
    macOS blocks Jolt at first, as it has no certificate from Apple.
    Open it once, then choose Open Anyway in System Settings, Privacy & Security.
  EOS
end
