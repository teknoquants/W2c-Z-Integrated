/*
Licence. MIT License.

Copyright (c) 2026 Roger Cooperman; A.E. Petrunina V.V.

Permission is herebygranted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the “Software”), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or sub‐tantial portions of the Software.

THE SOFTWARE IS PROVIDED “AS IS”, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED,
INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE
AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE   SOFTWARE.

Previously released W2 materials retain their own attribution.
*/

// Hardy Z on the critical line, via Euler--Maclaurin and Stirling.
#include <cmath>
#include <complex>
#include <cstdio>
#include <cstdlib>
#include <vector>
using C = std::complex<double>;
const double pi = std::acos(-1.);
const double bfac[] = {1./12.,-1./720.,1./30240.,-1./1209600.,1./47900160.,
                      -691./1307674368000.,7./523069747200.,-3617./10670622842880000.};
std::vector<double> logs(10000), invsqrt(10000);
double theta(double t){
    C z(.25,t*.5), correction(0);
    for(int j=0;j<10;++j){correction-=std::log(z);z+=1.;}
    const C zz=1./(z*z);
    C series=1./12.+zz*(-1./360.+zz*(1./1260.+zz*(-1./1680.+zz/1188.)));
    return std::imag((z-.5)*std::log(z)-z+series/z+correction)-.5*t*std::log(pi);
}
double hardy(double t){
    // t/(2 pi M) <= 1/3 limits the asymptotic remainder.
    const int m = 40+int(3*t/(2*pi));
    if(m>=int(logs.size())) std::exit(3);
    double re=0, im=0;
    for(int k=1;k<m;++k){
        double angle=-t*logs[k];
        re+=invsqrt[k]*std::cos(angle);
        im+=invsqrt[k]*std::sin(angle);
    }
    C s(.5,t), tail=double(m)/(s-1.)+.5, y=s/double(m);
    for(int j=0;j<8;++j){
        tail+=bfac[j]*y;
        y*=(s+double(2*j+1))*(s+double(2*j+2))/double(m*m);
    }
    C result=C(re,im)+tail*std::polar(invsqrt[m],-t*logs[m]);
    return std::real(result*std::polar(1.,theta(t)));
}
int main(int argc, char** argv){
    const int goal=argc>1?std::atoi(argv[1]):10000;
    for(size_t k=1;k<logs.size();++k){logs[k]=std::log(double(k));invsqrt[k]=1./std::sqrt(double(k));}
    double lo=12, flo=hardy(lo);
    std::printf("index,ordinate,bracket_low,bracket_high\n");
    int count=0;
    while(count<goal && lo<15000){
        double hi=lo+.07, fhi=hardy(hi);
        if(flo*fhi<0){
            double a=lo,b=hi,fa=flo,fb=fhi;
            for(int it=0;it<35;++it){
                double c=(a*fb-b*fa)/(fb-fa);
                if(c<=a || c>=b || it%5==4) c=(a+b)/2;
                double fc=hardy(c);
                if(std::abs(fc)<8e-11 || b-a<1e-10){a=b=c;break;}
                if(fa*fc<0){b=c;fb=fc;}else{a=c;fa=fc;}
            }
            std::printf("%d,%.11f,%.8f,%.8f\n",++count,(a+b)/2,lo,hi);
        }
        lo=hi;flo=fhi;
    }
    return count==goal?0:2;
}
