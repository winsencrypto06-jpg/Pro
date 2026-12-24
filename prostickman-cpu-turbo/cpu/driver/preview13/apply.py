from pathlib import Path
import shutil

dst = Path("upstream/src/Pipeline")
s = dst / "SpirvShaderSampling.cpp"
shutil.copyfile(Path(__file__).with_name("quad.hpp"), dst / "TurboQuad.hpp")
p = s.read_text()
assert p.count("namespace sw {") == 1
p = p.replace(
    "namespace sw {",
    """#include "TurboQuad.hpp"
namespace sw {
namespace {
class CpuQuadRoutine final : public rr::Routine
{
    const void *callback;
public:
    explicit CpuQuadRoutine(void (*ptr)(void*,void*,void*,void*)) : callback(reinterpret_cast<const void *>(ptr)) {}
    const void *getEntry(int = 0) const override { return callback; }
};
}""",
)
anchor = "return emitSamplerRoutine(instruction, samplerState);"
assert p.count(anchor) == 1
p = p.replace(
    anchor,
    """static_assert(offsetof(Mipmap, width)==32 && offsetof(Mipmap,height)==48 && offsetof(Mipmap,pitchP)==96,"Unsupported layout");
        const auto& m = imageViewState.mapping;
        const bool half = imageViewState.format == VK_FORMAT_R16G16B16A16_SFLOAT;
        if((half || imageViewState.format==VK_FORMAT_R8G8B8A8_UNORM) &&
           imageViewState.singleMipLevel && type==VK_IMAGE_VIEW_TYPE_2D &&
           instruction.samplerMethod==Implicit && instruction.variant==None &&
           instruction.coordinates==2 && !instruction.offset && !instruction.sample && !instruction.arrayed &&
           samplerState.addressingModeU==ADDRESSING_CLAMP && samplerState.addressingModeV==ADDRESSING_CLAMP &&
           samplerState.textureFilter==FILTER_LINEAR && !samplerState.unnormalizedCoordinates &&
           samplerState.highPrecisionFiltering && !samplerState.compareEnable &&
           m.r==VK_COMPONENT_SWIZZLE_R && m.g==VK_COMPONENT_SWIZZLE_G &&
           m.b==VK_COMPONENT_SWIZZLE_B && m.a==VK_COMPONENT_SWIZZLE_A &&
           __builtin_cpu_supports("avx2") && __builtin_cpu_supports("f16c"))
        {
            fprintf(stderr,"CPU_QUAD_13 format=%u\\n",unsigned(imageViewState.format));
            return std::shared_ptr<rr::Routine>(new CpuQuadRoutine(half ? &turbo13::kernel<true> : &turbo13::kernel<false>));
        }
        """
    + anchor,
)
s.write_text(p)
