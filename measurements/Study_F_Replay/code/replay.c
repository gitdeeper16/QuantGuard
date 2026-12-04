// Study F: replay of a recorded 0-RTT first flight against a fresh server connection
#include <openssl/ssl.h>
#include <openssl/err.h>
#include <openssl/provider.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const char*EARLY="GET /index HTTP/1.1\r\nHost: example.test\r\n\r\n";
static int pump(BIO*f,BIO*t,char*keep,int*kl){char b[65536];int tot=0,n;while((n=BIO_read(f,b,sizeof b))>0){if(keep){memcpy(keep+tot,b,n);}BIO_write(t,b,n);tot+=n;}if(kl)*kl=tot;return tot;}
static SSL_CTX*mk(int srv,const char*g,int stateless,int ar){SSL_CTX*c=SSL_CTX_new(srv?TLS_server_method():TLS_client_method());
 SSL_CTX_set_min_proto_version(c,TLS1_3_VERSION);SSL_CTX_set1_groups_list(c,g);
 if(srv){SSL_CTX_use_certificate_chain_file(c,"c.pem");SSL_CTX_use_PrivateKey_file(c,"k.pem",SSL_FILETYPE_PEM);SSL_CTX_set_num_tickets(c,1);SSL_CTX_set_max_early_data(c,16384);
  if(!stateless)SSL_CTX_set_options(c,SSL_OP_NO_TICKET);if(!ar)SSL_CTX_set_options(c,SSL_OP_NO_ANTI_REPLAY);
  SSL_CTX_set_session_cache_mode(c,SSL_SESS_CACHE_SERVER);SSL_CTX_set_session_id_context(c,(unsigned char*)"qg",2);}
 else{SSL_CTX_set_verify(c,SSL_VERIFY_NONE,NULL);SSL_CTX_set_session_cache_mode(c,SSL_SESS_CACHE_CLIENT);}return c;}
static int srv_try(SSL*s,BIO*r,BIO*w,const char*flight,int fl,int*got_early){ // feed bytes, ask server for early data
 BIO_write(r,flight,fl);char buf[512];size_t rd=0;int rr;*got_early=0;
 for(int g=0;g<3;g++){rr=SSL_read_early_data(s,buf,sizeof buf,&rd);if(rr==SSL_READ_EARLY_DATA_SUCCESS&&rd>0){*got_early=1;return 1;}if(rr==SSL_READ_EARLY_DATA_FINISH)return 0;if(rr==SSL_READ_EARLY_DATA_ERROR)return -1;}
 return 0;}
int main(int argc,char**argv){OSSL_PROVIDER_load(NULL,"default");OSSL_PROVIDER_load(NULL,"oqsprovider");
 const char*g=argv[1];int K=atoi(argv[2]);
 struct{const char*nm;int st,ar;}cfg[3]={{"stateless tickets, anti-replay ON (default)",1,1},{"stateless tickets, SSL_OP_NO_ANTI_REPLAY",1,0},{"stateful tickets (server cache), anti-replay ON",0,1}};
 for(int c=0;c<3;c++){SSL_CTX*sc=mk(1,g,cfg[c].st,cfg[c].ar),*cc=mk(0,g,1,1);
  // prep session
  SSL*c0=SSL_new(cc),*s0=SSL_new(sc);BIO*a=BIO_new(BIO_s_mem()),*b=BIO_new(BIO_s_mem()),*d=BIO_new(BIO_s_mem()),*e=BIO_new(BIO_s_mem());
  SSL_set_bio(c0,a,b);SSL_set_bio(s0,d,e);SSL_set_connect_state(c0);SSL_set_accept_state(s0);
  for(int i=0;i<6;i++){SSL_do_handshake(c0);pump(b,d,0,0);SSL_do_handshake(s0);pump(e,a,0,0);}
  char x[16];SSL_read(c0,x,16);SSL_SESSION*ses=SSL_get1_session(c0);SSL_set_shutdown(c0,3);SSL_set_shutdown(s0,3);SSL_free(c0);SSL_free(s0);
  // legitimate 0-RTT connection, recording the client's first flight
  SSL*c1=SSL_new(cc),*s1=SSL_new(sc);BIO*a1=BIO_new(BIO_s_mem()),*b1=BIO_new(BIO_s_mem()),*d1=BIO_new(BIO_s_mem()),*e1=BIO_new(BIO_s_mem());
  SSL_set_bio(c1,a1,b1);SSL_set_bio(s1,d1,e1);SSL_set_connect_state(c1);SSL_set_accept_state(s1);SSL_set_session(c1,ses);SSL_set_max_early_data(c1,16384);
  size_t w;SSL_write_early_data(c1,EARLY,strlen(EARLY),&w);
  static char rec[65536];int rl=0;pump(b1,d1,rec,&rl);
  char buf[512];size_t rd;int rr=SSL_read_early_data(s1,buf,sizeof buf,&rd);int orig=(rr==SSL_READ_EARLY_DATA_SUCCESS&&rd>0);
  // replays
  int acc=0;for(int k=0;k<K;k++){SSL*s2=SSL_new(sc);BIO*r2=BIO_new(BIO_s_mem()),*w2=BIO_new(BIO_s_mem());SSL_set_bio(s2,r2,w2);SSL_set_accept_state(s2);int ge;srv_try(s2,r2,w2,rec,rl,&ge);acc+=ge;SSL_set_shutdown(s2,3);SSL_free(s2);ERR_clear_error();}
  printf("%-52s group=%s original_accepted=%d replays_accepted=%d/%d first_flight=%dB\n",cfg[c].nm,g,orig,acc,K,rl);}
 return 0;}
