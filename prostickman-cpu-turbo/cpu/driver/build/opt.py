from pathlib import Path

p = Path("upstream/src/Reactor/LLVMJIT.cpp")
s = p.read_text()
hook = "passManager.add(llvm::createInstructionCombiningPass());"
assert s.count(hook) == 1
p.write_text(
    s.replace(
        hook,
        hook
        + """
        // Reuse identical expressions, hoist invariant work, preserve strict FP.
        passManager.add(llvm::createCFGSimplificationPass());
        passManager.add(llvm::createEarlyCSEPass());
        passManager.add(llvm::createLoopRotatePass());
        passManager.add(llvm::createLICMPass());
        passManager.add(llvm::createNewGVNPass());
        passManager.add(llvm::createDeadStoreEliminationPass());
        passManager.add(llvm::createInstructionCombiningPass());
        passManager.add(llvm::createCFGSimplificationPass());""",
    )
)
