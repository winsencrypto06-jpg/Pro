import re
from pathlib import Path

reactor = Path("upstream/src/Reactor/LLVMReactor.cpp")
s, n = re.subn(
    r"bool HasRcp(Sqrt)?Approx\(\)\n\{[^}]+\}",
    r"bool HasRcp\1Approx()\n{\n\treturn false;\n}",
    reactor.read_text(),
)
assert n == 2
reactor.write_text(s)
