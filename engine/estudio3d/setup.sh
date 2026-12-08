#!/usr/bin/env bash
# Entorno del estilo "estudio 3D": todo lo del noche neón + Blender como módulo de Python (bpy) + OpenGL por software (Mesa) + Xvfb.
set -e
cd "$(dirname "$0")/../.." && bash engine/neon/setup.sh
python3 -c "import bpy" 2>/dev/null || pip install --break-system-packages -q bpy
if ! command -v xvfb-run >/dev/null || [ ! -e /usr/share/glvnd/egl_vendor.d/50_mesa.json ]; then
  (apt-get install -y -q libegl-mesa0 libgl1-mesa-dri libegl1 xvfb >/dev/null 2>&1) || \
  (apt-get update -q >/dev/null 2>&1 && apt-get install -y -q libegl-mesa0 libgl1-mesa-dri libegl1 xvfb >/dev/null 2>&1)
fi
python3 -c "import bpy; print('bpy', bpy.app.version_string)" && command -v xvfb-run >/dev/null && echo "listo (estudio 3D)" || echo "AVISO: falta bpy o xvfb"
