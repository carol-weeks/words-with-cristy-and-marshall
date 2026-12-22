# Word Fun with Cristy and Marshall for Sona and other Linux systems,
# packaged with Nix. Uses the ready-built Linux version
# (WordFun-Linux.tar.gz, made with "nvgt -c -plinux word_fun.nvgt"), and
# gives it the libraries it needs. Speech goes to the running screen reader:
# Linda answers the Orca speak service the program uses, and so does Orca.
# With no screen reader running, it speaks through speech-dispatcher.
{ lib, stdenv, fetchurl, makeWrapper, bundle ? null
, dbus, libarchive, libx11, libxext, libxcursor, libxi, libxrandr, libxfixes
, libxscrnsaver, libxrender, libxinerama, libxkbcommon, wayland, libGL
, libpulseaudio, alsa-lib, pipewire, speechd-minimal, udev, libdecor }:

let
  version = "1.1.0";
  libs = [ dbus.lib libarchive.lib libx11 libxext libxcursor libxi libxrandr
    libxfixes libxscrnsaver libxrender libxinerama libxkbcommon wayland libGL
    libpulseaudio alsa-lib pipewire speechd-minimal udev.out libdecor ];
in stdenv.mkDerivation {
  pname = "word-fun";
  inherit version;
  src = if bundle != null then bundle else fetchurl {
    url = "https://github.com/jhdrummer3/word-fun/releases/download/v${version}/WordFun-Linux.tar.gz";
    hash = "sha256-ujzFUHMSLb4N7S/6A7vS2uWkx4jE6InsHA5ffbN0sEY=";
  };
  sourceRoot = ".";
  nativeBuildInputs = [ makeWrapper ];
  # The program keeps its script at the end of the program file: leave it whole.
  dontStrip = true;
  dontPatchELF = true;
  installPhase = ''
    runHook preInstall
    mkdir -p $out/share/word-fun $out/bin $out/share/applications
    cp -r WordFun sounds fonts README.txt $out/share/word-fun/
    chmod +x $out/share/word-fun/WordFun
    makeWrapper $out/share/word-fun/WordFun $out/bin/word-fun \
      --chdir $out/share/word-fun \
      --prefix LD_LIBRARY_PATH : ${lib.makeLibraryPath libs}
    install -m644 ${./word-fun.desktop} $out/share/applications/word-fun.desktop
    runHook postInstall
  '';
  meta = {
    description = "40 talking word games from Pre-K to College, with Cristy and Marshall the robots";
    homepage = "https://github.com/jhdrummer3/word-fun";
    license = lib.licenses.agpl3Plus;
    platforms = [ "x86_64-linux" ];
    mainProgram = "word-fun";
  };
}
