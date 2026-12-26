cask "jolt-canary" do
  version "0.1.0-canary.30"
  sha256 "37e209475ea5d5f95f0404b40e155cb727fc23de366a5e612ea99e923a26d626"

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
