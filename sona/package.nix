# Words with Cristy & Marshall for Sona and other Linux systems,
# packaged with Nix. Uses the ready-built Linux version
# (WordsWithCristyAndMarshall-Linux.tar.gz, made with "nvgt -c -plinux word_fun.nvgt"), and
# gives it the libraries it needs. Speech goes to the running screen reader:
# Linda answers the Orca speak service the program uses, and so does Orca.
# With no screen reader running, it speaks through speech-dispatcher.
# Cristy and Marshall's robot voices are made with eSpeak NG (espeak-ng).
{ lib, stdenv, fetchurl, makeWrapper, bundle ? null
, dbus, libarchive, libx11, libxext, libxcursor, libxi, libxrandr, libxfixes
, libxscrnsaver, libxrender, libxinerama, libxkbcommon, wayland, libGL
, libpulseaudio, alsa-lib, pipewire, speechd-minimal, udev, libdecor, espeak-ng }:

let
  version = "2.2.0";
  libs = [ dbus.lib libarchive.lib libx11 libxext libxcursor libxi libxrandr
    libxfixes libxscrnsaver libxrender libxinerama libxkbcommon wayland libGL
    libpulseaudio alsa-lib pipewire speechd-minimal udev.out libdecor ];
in stdenv.mkDerivation {
  pname = "word-fun";
  inherit version;
  src = if bundle != null then bundle else fetchurl {
    url = "https://github.com/sona-groop/words-with-cristy-and-marshall/releases/download/v${version}/WordsWithCristyAndMarshall-Linux.tar.gz";
    hash = "sha256-u7nUvwRf8anKeEyk7fazeoAOju/QHkv8X9//PiEkqRw=";
  };
  sourceRoot = ".";
  nativeBuildInputs = [ makeWrapper ];
  # The program keeps its script at the end of the program file: leave it whole.
  dontStrip = true;
  dontPatchELF = true;
  installPhase = ''
    runHook preInstall
    mkdir -p $out/share/word-fun $out/bin $out/share/applications
    cp -r WordsWithCristyAndMarshall sounds fonts README.txt $out/share/word-fun/
    chmod +x $out/share/word-fun/WordsWithCristyAndMarshall
    makeWrapper $out/share/word-fun/WordsWithCristyAndMarshall $out/bin/word-fun \
      --chdir $out/share/word-fun \
      --prefix LD_LIBRARY_PATH : ${lib.makeLibraryPath libs} \
      --suffix PATH : ${lib.makeBinPath [ espeak-ng ]}
    install -m644 ${./word-fun.desktop} $out/share/applications/word-fun.desktop
    runHook postInstall
  '';
  meta = {
    description = "105 talking word games and puzzles from Pre-K to College, with Cristy and Marshall the robots";
    homepage = "https://github.com/jhdrummer3/words-with-cristy-and-marshall";
    license = lib.licenses.agpl3Plus;
    platforms = [ "x86_64-linux" ];
    mainProgram = "word-fun";
  };
}
