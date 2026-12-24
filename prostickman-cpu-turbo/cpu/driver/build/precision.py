"""Match the reference SwiftShader Subzero instructions on x86-64.
Only ordinary MulAdd is non-fused. Explicit FMA stays fused as required.
"""

from pathlib import Path
import re

file = Path("upstream/src/Reactor/LLVMReactor.cpp")
s = file.read_text()
r, n = re.subn(
    r"(RValue<(?:Float4|SIMD::Float)> MulAdd\(RValue<[^\n]*\n\{)\n[^}]+?llvm::Intrinsic::fmuladd, [^\n]+\n[^\n]+\n}",
    r"\1\n\treturn x * y + z;\n}",
    s,
)
if n != 2:
    raise ValueError(n)
file.write_text(r)
