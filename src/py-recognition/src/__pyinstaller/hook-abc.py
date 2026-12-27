from PyInstaller.utils.hooks import collect_dynamic_libs, collect_data_files, collect_all
import sysconfig
import os

hiddenimports = [
    "whisper",
    "faster_whisper",
    "hf_xet",
    "transformers",
    "torch",
    "tensorflow",
    "tensorflow_hub",
#    "moonshine_voice",
    "charset_normalizer",
]


datas = []
datas += collect_data_files("src.resources")
datas += collect_data_files("silero_vad")
datas += collect_data_files("transformers", include_py_files=True, includes=["**/*.py"])
datas += collect_data_files("kernels")


binaries = []
binaries += collect_dynamic_libs("openvr")
binaries += collect_dynamic_libs("moonshine_voice")
binaries += collect_dynamic_libs("src", destdir="./")
# --add-binary "./.venv/Lib/site-packages/openvr/*.dll;./openvr"


# triton
d, b, h = collect_all("triton")
hiddenimports += h
datas += d
binaries += b

# triton付属のtcc用
include=sysconfig.get_path("include")
libs=os.path.join(include, "..", "libs")
datas += [
    (include, "include"),
    (libs, "libs"),
]