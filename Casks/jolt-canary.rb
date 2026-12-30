cask "jolt-canary" do
  version "0.1.0-canary.286"
  sha256 "d38641ccf17c2ed78b08e5deb62cb5b0ed6d2118e5b1be71e1a9d5e1b3ae36d4"

  url "https://github.com/jolteditor/jolt/releases/download/canary/jolt-#{version}-macos-aarch64.tar.gz"
  name "Jolt Canary"
  desc "Code editor, in its newest builds"
  homepage "https://github.com/jolteditor/jolt"

  livecheck do
    url "https://updates.jolteditor.com/canary.json"
    strategy :json do |json|
      JSON.parse(json["feed"])["version"]
    end
  end

  auto_updates true
  depends_on arch: :arm64
  depends_on :macos

  app "Jolt Canary.app"
  binary "#{appdir}/Jolt Canary.app/Contents/Resources/bin/jolt-canary"

  uninstall quit: "com.jolteditor.JoltCanary"

  zap trash: [
    "~/Library/Application Support/Jolt Canary",
    "~/Library/Caches/Jolt Canary",
    "~/Library/Preferences/com.jolteditor.JoltCanary.plist",
    "~/Library/Saved Application State/com.jolteditor.JoltCanary.savedState",
  ]

  caveats <<~EOS
    macOS blocks Jolt Canary at first, as it has no certificate from Apple.
    Open it once, then choose Open Anyway in System Settings, Privacy & Security.
  EOS
end
