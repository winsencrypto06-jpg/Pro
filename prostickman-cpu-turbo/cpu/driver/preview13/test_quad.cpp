// Local differential check for the new sampler, independent of the film and kit.
// g++ -std=c++17 -O2 -ffp-contract=off test_quad.cpp -o test_quad
#include "quad.hpp"
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <random>
#include <vector>

struct alignas(64) Fixture {
    const void *bytes;
    char padding[24];
    int w[4],h[4],reserved[8],pitch[4];
};
static float halfValue(unsigned v){
    const int exponent = (v>>10)&31;
    const float mag = exponent ? std::ldexp(1024+(v&1023),exponent-25) : std::ldexp(v&1023,-24);
    return v&32768 ? -mag : mag;
}
static float blend(float a,float b,float f){return a+f*(b-a);}
int main(){
    if(!__builtin_cpu_supports("avx2") || !__builtin_cpu_supports("f16c")){
        std::puts("SKIP: AVX2 and F16C required");
        return 77;
    }
    std::mt19937 rng(8371);
    std::uniform_real_distribution<float> coords(-0.12f,1.12f);
    unsigned total=0;
    for(bool half:{false,true}){
        for(int w:{1,2,3,17,64,135,540,1080}){
            int h=w+3,p=w+(w%3);
            std::vector<unsigned char> bytes(p*h*(half?8:4));
            for(auto &v:bytes)v=rng();
            // The scalar reference checks finite FP16 numbers including signed zero.
            if(half)for(size_t n=1;n<bytes.size();n+=2){
                if((bytes[n]&0x7c)==0x7c)bytes[n]^=0x04;
            }
            Fixture t{}; t.bytes=bytes.data();
            for(int i=0;i<4;++i){t.w[i]=w;t.h[i]=h;t.pitch[i]=p;}
            for(int sample=0;sample<32768;++sample){
                float uv[8],dest[16];
                for(float &c:uv)c=coords(rng);
                if(sample%7==0){
                    uv[0]=0;uv[1]=1;uv[2]=.5f/w;uv[3]=1-.5f/w;
                    uv[4]=1;uv[5]=0;
                }
                (half?turbo13::kernel<true>:turbo13::kernel<false>)(&t,uv,dest,nullptr);
                for(int lane=0;lane<4;++lane){
                    float x=std::clamp(uv[lane],0.f,0x1.fffffep-1f)*w-.5f;
                    float y=std::clamp(uv[lane+4],0.f,0x1.fffffep-1f)*h-.5f;
                    int i=std::floor(x),j=std::floor(y);
                    float fu=x-i,fv=y-j;
                    for(int c=0;c<4;++c){
                        auto texel=[&](int u,int v)->float{
                            auto idx=4*(std::clamp(u,0,w-1)+std::clamp(v,0,h-1)*p)+c;
                            if(!half)return float(bytes[idx])*256;
                            return halfValue(bytes[idx*2]+256u*bytes[idx*2+1]);
                        };
                        float a=blend(texel(i,j),texel(i+1,j),fu);
                        float b=blend(texel(i,j+1),texel(i+1,j+1),fu);
                        float ref=blend(a,b,fv);
                        if(!half)ref*=1.f/65280;
                        if(std::memcmp(&ref,&dest[4*c+lane],4)){
                            std::fprintf(stderr,"Mismatch at %u\n",total);
                            return 1;
                        }
                        ++total;
                    }
                }
            }
        }
    }
    std::printf("PASS %u exact output channels\n",total);
}
