// Study J: dudect-style (Reparaz et al. 2017) fixed-vs-random ciphertext timing test on ML-KEM-768 decapsulation + positive control
#include <oqs/oqs.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <time.h>
#include <x86intrin.h>
typedef struct{double n[2],m[2],M2[2];}W;
static void push(W*w,int c,double x){w->n[c]++;double d=x-w->m[c];w->m[c]+=d/w->n[c];w->M2[c]+=d*(x-w->m[c]);}
static double tstat(W*w){double v0=w->M2[0]/(w->n[0]-1),v1=w->M2[1]/(w->n[1]-1);return (w->m[0]-w->m[1])/sqrt(v0/w->n[0]+v1/w->n[1]);}
static int cmpd(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
// positive control: early-exit comparison, secret-dependent
static volatile int sink;
static int leaky_cmp(const unsigned char*a,const unsigned char*b,int n){for(int i=0;i<n;i++)if(a[i]!=b[i])return i;return n;}
int main(int argc,char**argv){
 long N=atol(argv[1]);OQS_KEM*k=OQS_KEM_new("ML-KEM-768");if(!k)return 1;
 unsigned char*pk=malloc(k->length_public_key),*sk=malloc(k->length_secret_key),*ss=malloc(k->length_shared_secret);
 unsigned char*ctf=malloc(k->length_ciphertext),*ctr=malloc(k->length_ciphertext),*ssx=malloc(k->length_shared_secret);
 OQS_KEM_keypair(k,pk,sk);OQS_KEM_encaps(k,ctf,ssx,pk);
 // two experiments: (A) fixed valid ct vs fresh valid ct ; (B) fixed valid ct vs random invalid ct (implicit rejection path)
 for(int exp=0;exp<3;exp++){
  W w={{0}};double *all=malloc(N*sizeof(double));char*cls=malloc(N);unsigned char*dum=malloc(k->length_ciphertext);
  double*raw=malloc(N*sizeof(double));
  // generate class sequence
  srand(12345+exp);for(long i=0;i<N;i++)cls[i]=rand()&1;
  size_t CL=k->length_ciphertext;unsigned char*pool=NULL;long n1=0;for(long i=0;i<N;i++)n1+=cls[i];
  pool=malloc((size_t)n1*CL);{long j=0;for(long i=0;i<N;i++)if(cls[i]){if(exp==0||exp==2)OQS_KEM_encaps(k,pool+(size_t)j*CL,ssx,pk);else OQS_randombytes(pool+(size_t)j*CL,CL);j++;}}
  unsigned char*buf=aligned_alloc(64,2048);long pj=0;
  for(long i=0;i<N;i++){
    unsigned char*ct;
    memcpy(buf,cls[i]?pool+(size_t)(pj++)*CL:ctf,CL);ct=buf;
    unsigned long long t0,t1;
    if(exp<2){_mm_lfence();t0=__rdtsc();OQS_KEM_decaps(k,ss,ct,sk);_mm_lfence();t1=__rdtsc();}
    else{ // positive control: leaky compare of ciphertext prefix against fixed ct
      _mm_lfence();t0=__rdtsc();sink=leaky_cmp(ct,ctf,k->length_ciphertext);_mm_lfence();t1=__rdtsc();}
    raw[i]=(double)(t1-t0);}
  // crop: percentile thresholds as in dudect
  memcpy(all,raw,N*sizeof(double));qsort(all,N,sizeof(double),cmpd);
  double maxt=0;int ths[4]={50,75,90,99};W ws[5]={{{0}}};
  for(long i=0;i<N;i++){push(&ws[0],cls[i],raw[i]);for(int j=0;j<4;j++){if(raw[i]<=all[(long)(N*ths[j]/100.0)>=N?N-1:(long)(N*ths[j]/100.0)])push(&ws[j+1],cls[i],raw[i]);}}
  double med0=0,med1=0;{double*a0=malloc(N*8),*a1=malloc(N*8);long n0=0,n1=0;for(long i=0;i<N;i++){if(cls[i])a1[n1++]=raw[i];else a0[n0++]=raw[i];}qsort(a0,n0,8,cmpd);qsort(a1,n1,8,cmpd);med0=a0[n0/2];med1=a1[n1/2];free(a0);free(a1);}
  printf("exp=%d(%s) N=%ld median_cycles fixed=%.0f other=%.0f  t(uncropped)=%.2f",exp,exp==0?"decaps fixed vs fresh-valid ct":exp==1?"decaps fixed vs random-invalid ct":"POSITIVE CONTROL leaky compare",N,med0,med1,tstat(&ws[0]));
  for(int j=1;j<5;j++)printf("  t(crop<=p%d)=%.2f",ths[j-1],tstat(&ws[j]));printf("\n");}
 return 0;}
