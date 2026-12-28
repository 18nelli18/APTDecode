#!/bin/bash
# Telecharge 16 enregistrements NOAA APT dans le dossier "signaux"
mkdir -p signaux && cd signaux || exit 1
prendre() {
  [ -s "$1.wav" ] && { echo "deja la : $1"; return; }
  echo "-> $1"
  curl -fL --retry 2 -# -o "$1.tmp" "$2" && mv "$1.tmp" "$1.wav" || { rm -f "$1.tmp"; echo "ECHEC : $1"; }
}

prendre 01_argentine "https://raw.githubusercontent.com/martinber/noaa-apt/48a9eb8321f722634aafd1f9dcf4d80e9bfe274d/docs/examples/argentina.wav"
prendre 02_europe_ouest "https://raw.githubusercontent.com/pat8901/aptdemod/9ab96656f918ff6752b2029353ab42b4deb841b5/documentation/samples/audio/western_europe.wav"
prendre 03_grands_lacs "https://raw.githubusercontent.com/dlew1716/APT/4aaa46e9de98d4ca95ee622a3fa1ca7faa2a5ba8/N18_4827.wav"
prendre 04_noaa17 "https://raw.githubusercontent.com/brainwagon/noaa-apt/0ede5620fb9dca972eff222b1285c7b8f4d3c6ba/jan13-noaa17-trimmed.wav"
prendre 05_noaa15 "https://raw.githubusercontent.com/ThatcherC/APT3000/27990e809fd7be139f008bc0eaec7419f2d80dd1/NOAA-15-0530.wav"
prendre 06_nuages "https://raw.githubusercontent.com/luisrr1590/APT-decoding-for-NOAA-satellites/e958712700f295f5960b458dc985eaec236d6aeb/wav11025.wav"
prendre 07_long "https://raw.githubusercontent.com/peterbbryan/NOAA-APT-decoder-experiments/261f74c3d00921db4368e1762a9bc56f67210410/06261434.wav"
prendre 08_chat "https://raw.githubusercontent.com/CameronMahaffey/Simple-APT/97973fb2b5968f0532e4c57bcbeea50f4d05c013/wav/png_example.wav"
prendre 09_20800hz "https://raw.githubusercontent.com/gobelc/sdr-apt/79eb4bd06c1e7111e20deb01ff80bd2a2dc94ca5/wav/fm_demod/2019.02.01.16.23.42.wav"
prendre 10_37500hz "https://raw.githubusercontent.com/sergiozc/get-NOAA-doppler/932ea5bebf73927a43be8ba4ff5d51da998315e7/HARDWARE/grabaciones/31_01_2023_NOAA19.wav"
prendre 11_coupures "https://raw.githubusercontent.com/pat8901/aptdemod/9ab96656f918ff6752b2029353ab42b4deb841b5/documentation/samples/audio/usa_midwest.wav"
prendre 12_parasites "https://raw.githubusercontent.com/filipsPL/autowx2/3fc90201010605b586510ee869a7b7d555ba8c6e/modules/noaa/tests/20180118-1504_NOAA-19.wav"
prendre 13_presque_mort "https://raw.githubusercontent.com/luisrr1590/APT-decoding-for-NOAA-satellites/e958712700f295f5960b458dc985eaec236d6aeb/testwav.wav"
prendre 14_stereo "https://raw.githubusercontent.com/zacstewart/apt-decoder/342a8bfcd5998733024c9132ca44fba1015c6f47/examples/example2.wav"
prendre 15_8bits "https://raw.githubusercontent.com/NoOverflow/APTSharp/b4409f2b281d17b240f3089c05f4e5f4b0e5ecff/APTSharpConsole/Example/noaa.wav"
prendre 16_float32 "https://raw.githubusercontent.com/LongHairedHacker/apt-decoder/44f95243f3bea15dd51efd07b6af14d0eef0fe4c/noaa19_short.wav"

echo; ls -lh *.wav