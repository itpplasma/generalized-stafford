// Exact expanded Ore-matrix square. Input coefficients lie in Z[i]/scale.
// The algebra is Q(i)[x0,x1,x2,x3,z,t]/(sum x_i^2+z^2-1)<D_t>.
// All coefficient arithmetic is overflow checked; an error is never a PASS.
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using Z=__int128_t;
Z plus(Z a,Z b){Z c;if(__builtin_add_overflow(a,b,&c))throw std::overflow_error("add");return c;}
Z minus(Z a,Z b){Z c;if(__builtin_sub_overflow(a,b,&c))throw std::overflow_error("subtract");return c;}
Z times(Z a,Z b){Z c;if(__builtin_mul_overflow(a,b,&c))throw std::overflow_error("multiply");return c;}
struct G{Z re=0,im=0;};
G gm(G a,G b){return {minus(times(a.re,b.re),times(a.im,b.im)),plus(times(a.re,b.im),times(a.im,b.re))};}
G scale(G a,Z b){return {times(a.re,b),times(a.im,b)};}
struct Term{uint64_t key;G c;};
using Poly=std::vector<Term>;
using Op=std::array<Poly,7>;
std::array<std::array<Op,4>,4> f;
using Acc=std::unordered_map<uint64_t,G>;
void add(Acc& a,uint64_t key,G g){auto& z=a[key];z.re=plus(z.re,g.re);z.im=plus(z.im,g.im);if(z.re==0&&z.im==0)a.erase(key);}
uint64_t binomial(int n,int k){uint64_t x=1;for(int i=1;i<=k;i++)x=x*(n+1-i)/i;return x;}
void product(Acc& acc,const Poly& a,const Poly& b,int derivative,int choose){
 for(auto const& aa:a)for(auto const& bb:b){
  unsigned tb=(bb.key>>40)&255;if(tb<(unsigned)derivative)continue;
  uint64_t factor=choose;for(int k=0;k<derivative;k++)factor*=tb-k;
  for(int v=0;v<6;v++){unsigned e=((aa.key>>(8*v))&255)+((bb.key>>(8*v))&255);if(e>250)throw std::overflow_error("monomial exponent");}
  uint64_t key=aa.key+bb.key-(uint64_t(derivative)<<40);
  G c=scale(gm(aa.c,bb.c),factor);
  unsigned ze=(key>>32)&255;
  if(ze<2)add(acc,key,c);
  else if(ze==2){key-=(uint64_t(2)<<32);add(acc,key,c);for(int k=0;k<4;k++)add(acc,key+(uint64_t(2)<<(8*k)),scale(c,-1));}
  else throw std::logic_error("input was not reduced in z");
 }
}
int main(int argc,char**argv){try{
 if(argc<2)throw std::runtime_error("usage: checker data [--negative-control]");
 std::ifstream in(argv[1]);if(!in)throw std::runtime_error("input open");
 long long denominator;size_t count;if(!(in>>denominator>>count))throw std::runtime_error("bad header");if(denominator<=0)throw std::runtime_error("bad denominator");
 for(size_t i=0;i<count;i++){
  int row,col,order;unsigned e[6];long long re,im;in>>row>>col>>order;
  for(auto&v:e)in>>v;in>>re>>im;if(!in||row<0||row>=4||col<0||col>=4||order<0||order>6||e[4]>1)throw std::runtime_error("bad term");
  uint64_t key=0;for(int j=0;j<6;j++){if(e[j]>=250)throw std::runtime_error("bad exponent");key|=uint64_t(e[j])<<(8*j);}
  f[row][col][order].push_back({key,{re,im}});
 }
 if(argc==3&&std::string(argv[2])=="--negative-control")f[0][0][0].push_back({0,{denominator,0}});
 unsigned checked=0;
 for(int row=0;row<4;row++)for(int col=0;col<4;col++){
  std::array<Acc,13> residual;
  for(int k=0;k<4;k++)for(int p=0;p<=6;p++)for(int q=0;q<=6;q++)
   for(int d=0;d<=p;d++)product(residual[p+q-d],f[row][k][p],f[k][col][q],d,(int)binomial(p,d));
  for(int p=0;p<=6;p++)for(auto const&term:f[row][col][p])add(residual[p],term.key,scale(term.c,-denominator));
  for(int p=0;p<=12;p++){if(!residual[p].empty()){
   std::cerr<<"FAIL: row "<<row<<" col "<<col<<" derivative "<<p<<" nonzero terms "<<residual[p].size()<<"\n";return 1;
  }checked++;}
  std::cout<<"PASS expanded f^2=f entry ("<<row<<","<<col<<") through derivative order 12\n"<<std::flush;
 }
 std::cout<<"PASS "<<checked<<" polynomial coefficients; exact overflow-checked Gaussian integers\n";
 return 0;
 }catch(std::exception const&e){std::cerr<<"ERROR: "<<e.what()<<"\n";return 2;}}
