cask "jolt-canary" do
  version "0.2.0-canary.313"
  sha256 "58f8d19d29a54b2ed6d4dae56cc2037d367055f7295efd3dc7fff618b40cc8e9"

  url "https://github.com/jolteditor/jolt/releases/download/canary-0.2.0-313/jolt-#{version}-macos-aarch64.tar.gz"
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

  # Remove this step once Apple notarizes the macOS releases.
  postflight_steps do
    run "/usr/bin/xattr", args: ["-dr", "com.apple.quarantine", "{{appdir}}/Jolt Canary.app"]
  end

  uninstall quit: "com.jolteditor.JoltCanary"

  zap trash: [
    "~/Library/Application Support/Jolt Canary",
    "~/Library/Caches/Jolt Canary",
    "~/Library/Preferences/com.jolteditor.JoltCanary.plist",
    "~/Library/Saved Application State/com.jolteditor.JoltCanary.savedState",
  ]

  caveats <<~EOS
    Apple hasn't notarized Jolt Canary. This cask removes quarantine from Jolt Canary.app,
    bypassing Gatekeeper's first-launch check for this app.
  EOS
end
