import ctypes
_z=ctypes.CDLL('/lib/x86_64-linux-gnu/libz.so.1');_z.zlibVersion.restype=ctypes.c_char_p;_z.compressBound.restype=ctypes.c_ulong
V=_z.zlibVersion().decode()
def compress(d,level=3):
    n=ctypes.c_ulong(_z.compressBound(ctypes.c_ulong(len(d))));b=ctypes.create_string_buffer(n.value)
    assert _z.compress2(b,ctypes.byref(n),d,ctypes.c_ulong(len(d)),level)==0;return b.raw[:n.value]
