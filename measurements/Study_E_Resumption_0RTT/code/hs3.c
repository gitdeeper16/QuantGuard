// Part II harness: full vs resumed (psk_dhe_ke) vs 0-RTT, in-memory BIOs. args: groups N csv
#include <openssl/ssl.h>
#include <openssl/err.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static double cpu(void){struct timespec t;clock_gettime(CLOCK_THREAD_CPUTIME_ID,&t);return t.tv_sec*1e6+t.tv_nsec/1e3;}
static int cmp(const void*a,const void*b){double x=*(double*)a,y=*(double*)b;return (x>y)-(x<y);}
static const char *EARLY="GET /index HTTP/1.1\r\nHost: example.test\r\n\r\n";
static SSL_CTX*mk(int srv,const char*grp,int stateless,int antireplay){
  SSL_CTX*c=SSL_CTX_new(srv?TLS_server_method():TLS_client_method());
  SSL_CTX_set_min_proto_version(c,TLS1_3_VERSION);SSL_CTX_set_max_proto_version(c,TLS1_3_VERSION);
  if(!SSL_CTX_set1_groups_list(c,grp)){ERR_print_errors_fp(stderr);exit(2);}
  if(srv){ if(SSL_CTX_use_certificate_chain_file(c,"c.pem")!=1||SSL_CTX_use_PrivateKey_file(c,"k.pem",SSL_FILETYPE_PEM)!=1){exit(3);}
    SSL_CTX_set_num_tickets(c,1); SSL_CTX_set_max_early_data(c,16384);
    if(!stateless) SSL_CTX_set_options(c,SSL_OP_NO_TICKET);
    if(!antireplay) SSL_CTX_set_options(c,SSL_OP_NO_ANTI_REPLAY);
    SSL_CTX_set_session_cache_mode(c,SSL_SESS_CACHE_SERVER);
    SSL_CTX_set_session_id_context(c,(unsigned char*)"qg",2);
  } else { SSL_CTX_set_verify(c,SSL_VERIFY_NONE,NULL); SSL_CTX_set_session_cache_mode(c,SSL_SESS_CACHE_CLIENT); }
  return c;}
static int pump(BIO*from,BIO*to){char b[65536];int tot=0,n;while((n=BIO_read(from,b,sizeof b))>0){BIO_write(to,b,n);tot+=n;}return tot;}
typedef struct{SSL*c,*s;BIO*cr,*cw,*sr,*sw;}Conn;
static Conn mkc(SSL_CTX*cc,SSL_CTX*sc){Conn k;k.c=SSL_new(cc);k.s=SSL_new(sc);
  k.cr=BIO_new(BIO_s_mem());k.cw=BIO_new(BIO_s_mem());k.sr=BIO_new(BIO_s_mem());k.sw=BIO_new(BIO_s_mem());
  SSL_set_bio(k.c,k.cr,k.cw);SSL_set_bio(k.s,k.sr,k.sw);SSL_set_connect_state(k.c);SSL_set_accept_state(k.s);return k;}
// run handshake; early=1 uses 0-RTT. returns 0 ok. out: cpu client, cpu server, bytes c2s, s2c, flights, early accepted
static int run(Conn*k,int early,double*ac,double*as,int*c2s,int*s2c,int*nfl,int*acc,int*first_c2s){
  int cd=0,sd=0,efin=0;*ac=*as=0;*c2s=*s2c=*nfl=0;*acc=0;char buf[256];size_t w,rd;int fb;int firstflag=1;
  if(early){double t=cpu();int r=SSL_write_early_data(k->c,EARLY,strlen(EARLY),&w);*ac+=cpu()-t;if(!r){ERR_print_errors_fp(stderr);return 4;}
    fb=pump(k->cw,k->sr);if(fb){*c2s+=fb;(*nfl)++;if(first_c2s&&firstflag)*first_c2s=fb;}firstflag=0;
    t=cpu();int rr=SSL_read_early_data(k->s,buf,sizeof buf,&rd);*as+=cpu()-t;(void)rr;
    fb=pump(k->sw,k->cr);if(fb){*s2c+=fb;(*nfl)++;}
  }
  for(int g=0;g<20&&!(cd&&sd);g++){
    if(!cd){double t=cpu();int r=SSL_do_handshake(k->c);*ac+=cpu()-t;if(r==1)cd=1;else if(SSL_get_error(k->c,r)!=SSL_ERROR_WANT_READ){ERR_print_errors_fp(stderr);return 6;}
      fb=pump(k->cw,k->sr);if(fb){*c2s+=fb;(*nfl)++;if(first_c2s&&firstflag)*first_c2s=fb;firstflag=0;}}
    if(!sd){double t=cpu();int r;
      if(early&&!efin){int rr=SSL_read_early_data(k->s,buf,sizeof buf,&rd);if(rr==SSL_READ_EARLY_DATA_FINISH)efin=1;r=0;if(rr==SSL_READ_EARLY_DATA_ERROR&&SSL_get_error(k->s,0)!=SSL_ERROR_WANT_READ){ERR_print_errors_fp(stderr);return 5;}if(efin)r=SSL_do_handshake(k->s);else r=-1;}
      else r=SSL_do_handshake(k->s);*as+=cpu()-t;if(r==1)sd=1;else if(!(early&&!efin)&&SSL_get_error(k->s,r)!=SSL_ERROR_WANT_READ){ERR_print_errors_fp(stderr);return 7;}
      fb=pump(k->sw,k->cr);if(fb){*s2c+=fb;(*nfl)++;}}
  }
  if(!(cd&&sd))return 8;
  if(early)*acc=(SSL_get_early_data_status(k->c)==SSL_EARLY_DATA_ACCEPTED);
  return 0;}
static SSL_SESSION*getsess(Conn*k){char b[1024];int g;for(g=0;g<4;g++){int r=SSL_read(k->c,b,sizeof b);(void)r;
  pump(k->sw,k->cr);} return SSL_get1_session(k->c);}
static void stats(const char*nm,double*a,int N,FILE*f){qsort(a,N,sizeof(double),cmp);double m=0;for(int i=0;i<N;i++)m+=a[i];m/=N;
  printf("%s mean=%.2f median=%.2f p5=%.2f p95=%.2f\n",nm,m,a[N/2],a[(int)(N*.05)],a[(int)(N*.95)]);}
int main(int argc,char**argv){
  const char*grp=argv[1];int N=atoi(argv[2]);const char*csv=argv[3];
  OSSL_PROVIDER_load(NULL,"default");OSSL_PROVIDER_load(NULL,"oqsprovider");
  SSL_CTX*sc=mk(1,grp,1,1),*cc=mk(0,grp,1,1);
  SSL_CTX_set_max_early_data(sc,16384);
  const char*mode_nm[3]={"full","resume","zrtt"};
  double *arr[3][2];for(int m=0;m<3;m++)for(int s=0;s<2;s++)arr[m][s]=malloc(N*sizeof(double));
  int by[3][2]={{0}},fl[3]={0},first[3]={0},acc[3]={0};
  for(int i=-100;i<N;i++){
    for(int m=0;m<3;m++){
      Conn k=mkc(cc,sc);double ac,as;int c2s,s2c,nfl,ac_,f1=0;
      SSL_SESSION*ses=NULL;
      if(m>0){ // prior full handshake to obtain a ticket
        Conn k0=mkc(cc,sc);double a0,b0;int x,y,z,q,f0;if(run(&k0,0,&a0,&b0,&x,&y,&z,&q,&f0)){fprintf(stderr,"prep fail\n");return 1;}
        ses=getsess(&k0);if(!ses){fprintf(stderr,"no session\n");return 1;}
        SSL_set_session(k.c,ses); if(m==2)SSL_set_max_early_data(k.c,16384);
        if(m==2&&SSL_SESSION_get_max_early_data(ses)==0){fprintf(stderr,"ticket has no early data\n");return 1;}
        SSL_set_shutdown(k0.c,3);SSL_set_shutdown(k0.s,3);SSL_free(k0.c);SSL_free(k0.s);
      }
      {int rc=run(&k,m==2,&ac,&as,&c2s,&s2c,&nfl,&ac_,&f1);if(rc){fprintf(stderr,"run fail m=%d rc=%d\n",m,rc);ERR_print_errors_fp(stderr);return 1;}}
      if(m>0&&!SSL_session_reused(k.c)){fprintf(stderr,"not reused m=%d\n",m);return 1;}
      if(m==2&&!ac_){fprintf(stderr,"early not accepted\n");return 1;}
      if(i==0){by[m][0]=c2s;by[m][1]=s2c;fl[m]=nfl;first[m]=f1;acc[m]=ac_;}
      if(i>=0){arr[m][0][i]=ac;arr[m][1][i]=as;}
      if(ses)SSL_SESSION_free(ses);
      SSL_set_shutdown(k.c,3);SSL_set_shutdown(k.s,3);SSL_free(k.c);SSL_free(k.s);
    }
  }
  FILE*f=fopen(csv,"w");
  for(int m=0;m<3;m++){printf("mode=%s group=%s N=%d bytes_c2s=%d bytes_s2c=%d flights=%d first_c2s=%d early_accepted=%d\n",mode_nm[m],grp,N,by[m][0],by[m][1],fl[m],first[m],acc[m]);
    for(int i=0;i<N;i++)fprintf(f,"%s,%.2f,%.2f\n",mode_nm[m],arr[m][0][i],arr[m][1][i]);
    stats("  client_cpu_us",arr[m][0],N,f);stats("  server_cpu_us",arr[m][1],N,f);}
  fclose(f);return 0;}
