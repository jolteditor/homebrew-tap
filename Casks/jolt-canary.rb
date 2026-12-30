cask "jolt-canary" do
  version "0.1.0-canary.277"
  sha256 "9e11c8bf52caab4eb8253eba27e8b803c57a9a3ed1fd2d973e550a8155d147f9"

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
