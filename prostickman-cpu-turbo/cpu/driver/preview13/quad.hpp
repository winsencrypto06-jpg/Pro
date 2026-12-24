// Exact 2D bilinear filtering for single level, normalized, clamped RGBA.
// No shader modifications. Four UVs, four neighbors, four channels per UV.
// Loads two horizontal neighbors at a time only inside a row.
#include <immintrin.h>
#include <cstdint>
#include <cstring>
namespace turbo13 {
#pragma GCC push_options
#pragma GCC target("avx2,f16c")
#pragma GCC optimize("O3","fp-contract=off","no-fast-math")
template<bool Half>
static inline __m256 row(const unsigned char *p, bool edge)
{
    if constexpr(Half) {
        const __m128i pair = edge ? _mm_unpacklo_epi64(_mm_loadu_si64(p),_mm_loadu_si64(p)) :
                                   _mm_loadu_si128(reinterpret_cast<const __m128i*>(p));
        return _mm256_cvtph_ps(pair);
    } else {
        __m128i pair = edge ? _mm_shuffle_epi32(_mm_loadu_si32(p),0) : _mm_loadu_si64(p);
        return _mm256_cvtepi32_ps(_mm256_slli_epi32(_mm256_cvtepu8_epi32(pair),8));
    }
}
template<bool Half, int Lane>
static inline __m128 bilinear(const unsigned char *base,__m128i top,__m128i bottom,
                             __m128 fu,__m128 fv,int edge)
{
    constexpr int stride=Half?8:4;
    bool single = (edge&(1<<Lane))!=0;
    auto a=row<Half>(base+stride*uint64_t(_mm_extract_epi32(top,Lane)),single);
    auto b=row<Half>(base+stride*uint64_t(_mm_extract_epi32(bottom,Lane)),single);
    auto left=_mm256_permute2f128_ps(a,b,0x20);
    auto right=_mm256_permute2f128_ps(a,b,0x31);
    auto u=_mm_permute_ps(fu,Lane*85);
    auto v=_mm_permute_ps(fv,Lane*85);
    auto w=_mm256_insertf128_ps(_mm256_castps128_ps256(u),u,1);
    auto dx=_mm256_mul_ps(w,_mm256_sub_ps(right,left));
    __m256 pair;
    // Keep the original source operand order even for quiet NaN payloads.
    asm("vaddps %2,%1,%0" : "=x"(pair) : "x"(left),"x"(dx));
    auto lo=_mm256_castps256_ps128(pair);
    auto hi=_mm256_extractf128_ps(pair,1);
    auto dy=_mm_mul_ps(v,_mm_sub_ps(hi,lo));
    __m128 result;
    asm("vaddps %2,%1,%0" : "=x"(result) : "x"(lo),"x"(dy));
    return Half ? result : _mm_mul_ps(result,_mm_set1_ps(1.0f/65280.0f));
}
static inline __m128 coord(__m128 x,__m128i extent)
{
    auto clipped=_mm_min_ps(_mm_max_ps(x,_mm_setzero_ps()),_mm_set1_ps(0x1.fffffep-1f));
    return _mm_sub_ps(_mm_mul_ps(clipped,_mm_cvtepi32_ps(extent)),_mm_set1_ps(0.5f));
}
template<bool Half>
static void kernel(void *tex, void *in, void *out, void *)
{
    auto data=static_cast<const unsigned char*>(tex);
    const unsigned char *base;
    std::memcpy(&base,data,sizeof(base));
    auto w=_mm_loadu_si128(reinterpret_cast<const __m128i*>(data+32));
    auto h=_mm_loadu_si128(reinterpret_cast<const __m128i*>(data+48));
    auto pitch=_mm_loadu_si128(reinterpret_cast<const __m128i*>(data+96));
    auto u=coord(_mm_loadu_ps(static_cast<float*>(in)),w);
    auto v=coord(_mm_loadu_ps(static_cast<float*>(in)+4),h);
    auto xf=_mm_floor_ps(u),yf=_mm_floor_ps(v);
    auto x=_mm_cvttps_epi32(xf),y=_mm_cvttps_epi32(yf);
    auto one=_mm_set1_epi32(1);
    auto edge=_mm_movemask_ps(_mm_castsi128_ps(_mm_or_si128(_mm_cmpgt_epi32(_mm_setzero_si128(),x),
                               _mm_cmpeq_epi32(x,_mm_sub_epi32(w,one)))));
    auto col=_mm_max_epi32(_mm_setzero_si128(),x);
    auto top=_mm_add_epi32(col,_mm_mullo_epi32(pitch,_mm_max_epi32(y,_mm_setzero_si128())));
    auto bottom=_mm_add_epi32(col,_mm_mullo_epi32(pitch,_mm_min_epi32(_mm_add_epi32(y,one),_mm_sub_epi32(h,one))));
    auto fu=_mm_sub_ps(u,xf), fv=_mm_sub_ps(v,yf);
    __m128 a=bilinear<Half,0>(base,top,bottom,fu,fv,edge);
    __m128 b=bilinear<Half,1>(base,top,bottom,fu,fv,edge);
    __m128 c=bilinear<Half,2>(base,top,bottom,fu,fv,edge);
    __m128 d=bilinear<Half,3>(base,top,bottom,fu,fv,edge);
    _MM_TRANSPOSE4_PS(a,b,c,d);
    float *dest=static_cast<float*>(out);
    _mm_storeu_ps(dest,a); _mm_storeu_ps(dest+4,b);
    _mm_storeu_ps(dest+8,c); _mm_storeu_ps(dest+12,d);
}
#pragma GCC pop_options
}
