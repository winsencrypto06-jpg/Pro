from pathlib import Path
import sys

n = int(sys.argv[1])
assert 1 <= n <= 4
file = Path("upstream/src/System/SwiftConfig.cpp")
s = file.read_text()
i = s.index("\tuint32_t threadCount = (config.threadCount")
j = s.index("\tauto affinity =", i)
s = (
    s[:i]
    + """    const uint32_t threadCount = std::min<size_t>(marl::Thread::numLogicalCPUs(), %d);
    fprintf(stderr,"CPU_POOL_13 threads=%%u\\n",threadCount);
"""
    % n
    + s[j:]
)
file.write_text(s)
