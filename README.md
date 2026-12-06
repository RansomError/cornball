# Handy Compress

A standalone, cross-platform video compressor.

- Type any target output size in GB; 29 GB is only an example, never a fixed preset.
- Keeps the original file unchanged and writes a separate MP4 output.
- Desktop releases bundle FFmpeg and ffprobe inside the app package. No manual installs, PATH edits, Python, or external media tools are needed.
- Android uses the AndroidX Media3 Transformer API and saves exported videos into Movies/Handy Compress.
- iPhone uses AVFoundation and the app's Files document folder.
- macOS builds are produced separately for Intel and Apple Silicon.

## Downloads

The latest tested packages are published in GitHub Releases under the nightly pre-release after every successful build:
https://github.com/RansomError/cornball/releases/tag/nightly

Platforms:
- Windows 10/11 x64 — ZIP containing the application and bundled media engine.
- Linux x64 — TAR.GZ containing the application and bundled media engine.
- macOS Intel — ZIP app bundle and bundled media engine.
- macOS Apple Silicon — ZIP app bundle and bundled media engine.
- Android — APK.
- iPhone — unsigned iOS app bundle for signing in Xcode. Apple Developer signing is required before installation on a physical iPhone; this build is not an App Store IPA.

## Build locally

Requires Flutter stable, plus the platform's native build tools. Desktop packages download the relevant FFmpeg build during CI and package it with the app.

## Licensing

The Handy Compress application source is MIT licensed. Third-party FFmpeg/x264 components retain their upstream licensing; build notices are packaged with desktop downloads.


Build workflow is registered on the default branch and builds this branch for release.
