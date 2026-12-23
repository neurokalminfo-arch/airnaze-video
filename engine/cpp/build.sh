#!/bin/bash
# Uso: bash engine/cpp/build.sh episodes/<id>   → compila escena.cpp en final_work/escena
set -e; R="$(cd "$(dirname "$0")/../.." && pwd)"; E="$(cd "$1" && pwd)"; mkdir -p "$E/final_work"
command -v g++ >/dev/null && command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq g++ ffmpeg >/dev/null)
g++ -std=c++20 -Ofast -march=native -fopenmp -w -I"$R/engine/cpp" "$E/escena.cpp" -o "$E/final_work/escena"; echo "compilado: $E/final_work/escena"
