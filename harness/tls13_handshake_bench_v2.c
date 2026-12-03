#include <openssl/ssl.h>
#include <openssl/err.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static double cpu(void){struct timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1e6+t.tv_nsec/1e3;}
static double wall(void){struct timespec t;clock_gettime(CLOCK_MONOTONIC,&t);return t.tv_sec*1e6+t.tv_nsec/1e3;}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
static SSL_CTX*mk(int srv,const char*grp){
  SSL_CTX*c=SSL_CTX_new(srv?TLS_server_method():TLS_client_method());
  SSL_CTX_set_min_proto_version(c,TLS1_3_VERSION);SSL_CTX_set_max_proto_version(c,TLS1_3_VERSION);
  if(!SSL_CTX_set1_groups_list(c,grp)){ERR_print_errors_fp(stderr);exit(2);}
  SSL_CTX_set_options(c,SSL_OP_NO_TICKET);
  if(srv){ if(SSL_CTX_use_certificate_chain_file(c,"c.pem")!=1||SSL_CTX_use_PrivateKey_file(c,"k.pem",SSL_FILETYPE_PEM)!=1){ERR_print_errors_fp(stderr);exit(3);} SSL_CTX_set_num_tickets(c,0);}
  else SSL_CTX_set_verify(c,SSL_VERIFY_NONE,NULL);
  return c;}
static int pump(BIO*from,BIO*to,int*flight_bytes){char b[65536];int tot=0,n;while((n=BIO_read(from,b,sizeof b))>0){BIO_write(to,b,n);tot+=n;}*flight_bytes=tot;return tot;}
int main(int argc,char**argv){
  const char*grp=argv[1];int N=atoi(argv[2]);const char*sgrp=argc>4?argv[4]:argv[1];
  OSSL_PROVIDER_load(NULL,"default");OSSL_PROVIDER_load(NULL,"oqsprovider");
  SSL_CTX*sc=mk(1,sgrp),*cc=mk(0,grp);
  double*tc=malloc(N*sizeof(double)),*ts=malloc(N*sizeof(double)),*tt=malloc(N*sizeof(double));
  int fl_dir[16],fl_by[16],nf=0;int tot_c2s=0,tot_s2c=0;
  for(int i=-200;i<N;i++){
    SSL*c=SSL_new(cc),*s=SSL_new(sc);
    BIO*cr=BIO_new(BIO_s_mem()),*cw=BIO_new(BIO_s_mem()),*sr=BIO_new(BIO_s_mem()),*sw=BIO_new(BIO_s_mem());
    SSL_set_bio(c,cr,cw);SSL_set_bio(s,sr,sw);SSL_set_connect_state(c);SSL_set_accept_state(s);
    double a=0,b=0,w0=wall();int cd=0,sd=0,nfl=0,c2s=0,s2c=0,fb;
    for(int g=0;g<20&&!(cd&&sd);g++){
      double t=cpu();int r=SSL_do_handshake(c);a+=cpu()-t; if(r==1)cd=1;else{int e=SSL_get_error(c,r);if(e!=SSL_ERROR_WANT_READ){ERR_print_errors_fp(stderr);fprintf(stderr,"c err %d\n",e);return 4;}}
      if(pump(cw,sr,&fb)){ if(i==0){fl_dir[nfl]=0;fl_by[nfl]=fb;} nfl++; c2s+=fb;}
      t=cpu();r=SSL_do_handshake(s);b+=cpu()-t; if(r==1)sd=1;else{int e=SSL_get_error(s,r);if(e!=SSL_ERROR_WANT_READ){ERR_print_errors_fp(stderr);fprintf(stderr,"s err %d\n",e);return 5;}}
      if(pump(sw,cr,&fb)){ if(i==0){fl_dir[nfl]=1;fl_by[nfl]=fb;} nfl++; s2c+=fb;}
    }
    if(!(cd&&sd)){fprintf(stderr,"incomplete\n");return 6;}
    if(i==0){nf=nfl;tot_c2s=c2s;tot_s2c=s2c;}
    if(i>=0){tc[i]=a;ts[i]=b;tt[i]=wall()-w0;}
    if(i==0){printf("negotiated_group=%s\n",SSL_group_to_name(c,SSL_get_negotiated_group(c)));}
    SSL_free(c);SSL_free(s);
  }
  printf("client_groups=%s server_groups=%s N=%d\nbytes_c2s=%d bytes_s2c=%d flights=%d:",grp,sgrp,N,tot_c2s,tot_s2c,nf);
  for(int k=0;k<nf;k++)printf(" %c%d",fl_dir[k]?'S':'C',fl_by[k]);printf("\n");
  double*arr[3]={tc,ts,tt};const char*nm[3]={"client_cpu_us","server_cpu_us","wall_us"};
  for(int k=0;k<3;k++){qsort(arr[k],N,sizeof(double),cmp);double m=0;for(int i=0;i<N;i++)m+=arr[k][i];m/=N;
    printf("%s mean=%.2f median=%.2f p5=%.2f p95=%.2f p99=%.2f\n",nm[k],m,arr[k][N/2],arr[k][(int)(N*.05)],arr[k][(int)(N*.95)],arr[k][(int)(N*.99)]);}
  FILE*f=fopen(argc>3?argv[3]:"/dev/null","w");if(f){for(int i=0;i<N;i++)fprintf(f,"%.2f,%.2f,%.2f\n",tc[i],ts[i],tt[i]);fclose(f);}
  return 0;}
