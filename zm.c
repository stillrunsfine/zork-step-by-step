/* zm.c: a small Z-machine (version 3 only) without a screen, the box with a slot.
 * Everything that can change during play lives in one struct, so a game can be copied, rewound and forked with memcpy.
 * Written from the Z-Machine Standards Document 1.1; compared with Frotz, letter by letter, by step2_frotz.py.
 * Build: python3 build_box.py. The dice are xoshiro256** and splitmix64 (Blackman and Vigna, public domain). */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXSTORY 131072
#define MAXDYN   16384
#define STACKW   2048
#define FRAMES   128
#define LOGMAX   512
#define OUTMAX   65536

typedef uint8_t u8; typedef uint16_t u16; typedef int16_t s16; typedef uint32_t u32; typedef uint64_t u64;

typedef struct { u32 ret; int store; int nloc; int base; u16 loc[15]; u32 self; } Frame;
typedef struct { u32 pc, caller; u16 range, result; } Roll;     /* caller: routine that called the rolling routine */
typedef struct {
  u8 mem[MAXDYN];
  u16 st[STACKW]; int sp;
  Frame fr[FRAMES]; int fp;
  u32 pc; int state;                 /* 0 new, 1 waiting for a line, 2 finished, 3 error */
  u32 tbuf, pbuf;
  int rmode; u64 s[4]; int fcount, finterval; long long fA;
  int script_n, script_i; u16 script[64];   /* forced dice: used first, in order */
  Roll log[LOGMAX]; int nlog; u64 rolls; u64 steps;
  char err[96];
} Z;

static u8 story[MAXSTORY]; static u32 slen, dyn, g_glob, g_obj, g_dict, g_abb;
static char out[OUTMAX]; static int on; static int o3 = 0, o3sp = 0; static u32 o3tab[16]; static int o1 = 1;

#define RB(a) ((a) < dyn ? z->mem[a] : story[a])
static inline u16 rw(Z*z, u32 a){ return (RB(a) << 8) | RB(a+1); }
static inline void wb(Z*z, u32 a, u8 v){ if (a < dyn) z->mem[a] = v; else { z->state = 3; snprintf(z->err, 96, "write to static %x pc %x", a, z->pc); } }
static inline void ww(Z*z, u32 a, u16 v){ wb(z,a,v>>8); wb(z,a+1,v&255); }

/* ---- dice ---- */
static u64 splitmix(u64*x){ u64 t = (*x += 0x9E3779B97F4A7C15ULL); t = (t ^ (t>>30)) * 0xBF58476D1CE4E5B9ULL; t = (t ^ (t>>27)) * 0x94D049BB133111EBULL; return t ^ (t>>31); }
static inline u64 rotl(u64 x,int k){ return (x<<k)|(x>>(64-k)); }
static u64 xo(Z*z){ u64*s=z->s; u64 r = rotl(s[1]*5,7)*9, t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45); return r; }
void zm_seed(Z*z, int mode, u64 seed){
  z->rmode = mode; z->script_n = z->script_i = 0;
  if (mode == 1) {                        /* the same generator dfrotz uses with -s N */
    if (seed < 1000 && seed > 0) { z->finterval = seed; z->fcount = 0; } else { z->finterval = 0; z->fA = (long long)seed; }
  } else { u64 x = seed; for (int i=0;i<4;i++) z->s[i] = splitmix(&x); }
}
static u16 roll(Z*z, int range){
  u16 r;
  if (z->script_i < z->script_n) r = z->script[z->script_i++];
  else if (z->rmode == 1) {
    if (z->finterval) { r = z->fcount++; if (z->fcount == z->finterval) z->fcount = 0; }
    else { z->fA = 0x015a4e35LL * (z->fA & 0xffffffff) + 1; r = (z->fA >> 16) & 0x7fff; }
    r = r % range + 1;
  } else r = (u16)(((__uint128_t)xo(z) * (u64)range) >> 64) + 1;   /* xoshiro256** */
  z->rolls++;
  if (z->nlog < LOGMAX) { Frame*f=&z->fr[z->fp]; Roll*l=&z->log[z->nlog++]; l->pc=z->pc; l->range=range; l->result=r; l->caller = z->fp>0 ? f->ret : 0; }
  return r;
}
void zm_script(Z*z, const u16*v, int n){ if (n>64) n=64; memcpy(z->script, v, n*2); z->script_n=n; z->script_i=0; }

/* ---- text ---- */
static void putch(int c){ if (o3sp) return; if (o1 && on < OUTMAX-1) out[on++] = (c==13)?'\n':(char)c; }
static void outc(Z*z, int c){
  if (o3sp) { u32 t=o3tab[o3sp-1]; u16 n=rw(z,t); wb(z,t+2+n,c); ww(z,t,n+1); return; }
  putch(c);
}
static const char*A0="abcdefghijklmnopqrstuvwxyz",*A1="ABCDEFGHIJKLMNOPQRSTUVWXYZ",*A2=" \n0123456789.,!?_#'\"/\\-:()";
static u32 ztext(Z*z, u32 a, int depth){
  int alpha=0, abb=0, zs=0, hi=0; u16 w;
  do { w = rw(z,a); a += 2;
    for (int i=10;i>=0;i-=5){ int c=(w>>i)&31;
      if (abb){ u32 e = rw(z, g_abb + 2*(32*(abb-1)+c)) * 2; if (depth<2) ztext(z,e,depth+1); abb=0; alpha=0; continue; }
      if (zs==1){ hi=c; zs=2; continue; } if (zs==2){ outc(z,(hi<<5)|c); zs=0; alpha=0; continue; }
      if (c==0){ outc(z,' '); alpha=0; } else if (c<=3){ abb=c; } else if (c==4){ alpha=1; } else if (c==5){ alpha=2; }
      else { if (alpha==2 && c==6) zs=1; else { outc(z, alpha==0?A0[c-6]:alpha==1?A1[c-6]:A2[c-6]); } if(zs==0) alpha=0; }
    }
  } while (!(w & 0x8000));
  return a;
}
static void pnum(Z*z, int v){ char b[16]; snprintf(b,16,"%d",v); for(char*p=b;*p;p++) outc(z,*p); }

/* ---- objects (version 3) ---- */
static inline u32 oaddr(int o){ return g_obj + 62 + (o-1)*9; }
static u32 props(Z*z,int o){ u32 a = rw(z, oaddr(o)+7); return a + 1 + 2*RB(a); }
static u32 pfind(Z*z,int o,int p){ u32 a = props(z,o); for(;;){ int s=RB(a); if(!s) return 0; int n=s&31; if(n==p) return a+1; if(n<p) return 0; a += 2+(s>>5); } }
static void unlinko(Z*z,int o){ u32 a=oaddr(o); int par=RB(a+4), sib=RB(a+5); if(!par) return;
  u32 pa=oaddr(par); if(RB(pa+6)==o) wb(z,pa+6,sib); else { int c=RB(pa+6); while(c && RB(oaddr(c)+5)!=o) c=RB(oaddr(c)+5); if(c) wb(z,oaddr(c)+5,sib); }
  wb(z,a+4,0); wb(z,a+5,0); }
static void inserto(Z*z,int o,int d){ unlinko(z,o); u32 a=oaddr(o), da=oaddr(d); wb(z,a+5,RB(da+6)); wb(z,a+4,d); wb(z,da+6,o); }

/* ---- variables ---- */
static u16 getv(Z*z,int v){ if(!v) return z->sp>0? z->st[--z->sp] : 0; if(v<16) return z->fr[z->fp].loc[v-1]; return rw(z,g_glob+2*(v-16)); }
static u16 peekv(Z*z,int v){ if(!v) return z->st[z->sp-1]; return getv(z,v); }
static void setv(Z*z,int v,u16 x){ if(!v){ if(z->sp>=STACKW){z->state=3;strcpy(z->err,"stack");return;} z->st[z->sp++]=x; } else if(v<16) z->fr[z->fp].loc[v-1]=x; else ww(z,g_glob+2*(v-16),x); }
static void setv_inplace(Z*z,int v,u16 x){ if(!v) z->st[z->sp-1]=x; else setv(z,v,x); }
static void ret(Z*z,u16 v){ Frame*f=&z->fr[z->fp]; if(z->fp==0){z->state=3;strcpy(z->err,"return from main");return;} z->sp=f->base; z->pc=f->ret; int s=f->store; z->fp--; setv(z,s,v); }
static void branch(Z*z,int c){ int b=RB(z->pc); z->pc++; int off; if(b&64) off=b&63; else { off=((b&63)<<8)|RB(z->pc); z->pc++; if(off&0x2000) off-=0x4000; }
  if (!!(b&128)==!!c){ if(off==0) ret(z,0); else if(off==1) ret(z,1); else z->pc += off-2; } }
#define STORE(x) do{ u16 _x=(x); int _v=RB(z->pc); z->pc++; setv(z,_v,_x); }while(0)

/* ---- reading a line ---- */
static u32 encode(const char*w,int n){ int zc[12],k=0; for(int i=0;i<n&&k<6;i++){ char c=w[i]; const char*p;
    if(c>='a'&&c<='z') zc[k++]=c-'a'+6; else if(c>=33 && (p=strchr(A2+2,c))){ zc[k++]=5; zc[k++]=(int)(p-A2)+6; } else { zc[k++]=5; zc[k++]=6; zc[k++]=(u8)c>>5; zc[k++]=c&31; } }
  while(k<6) zc[k++]=5; return ((u32)((zc[0]<<10)|(zc[1]<<5)|zc[2])<<16)|((zc[3]<<10)|(zc[4]<<5)|zc[5])|0x8000; }
static u16 lookup(Z*z,const char*w,int n){ u32 d=g_dict; int ns=RB(d); d+=1+ns; int el=RB(d); int cnt=rw(z,d+1); d+=3; u32 k=encode(w,n);
  int lo=0,hi=cnt-1; while(lo<=hi){ int m=(lo+hi)/2; u32 a=d+m*el; u32 v=((u32)rw(z,a)<<16)|rw(z,a+2); if(v==k) return a; if(v<k) lo=m+1; else hi=m-1; } return 0; }
static void feed(Z*z,const char*line){ u32 t=z->tbuf,p=z->pbuf; int max=RB(t)-1, n=0; char b[256];
  for(;line[n]&&n<max&&n<255;n++){ char c=line[n]; if(c>='A'&&c<='Z') c+=32; b[n]=c; wb(z,t+1+n,c); } wb(z,t+1+n,0);
  int ns=RB(g_dict); int maxw=RB(p),nw=0,i=0;
  while(i<n && nw<maxw){ if(b[i]==' '){i++;continue;} int s=0; for(int j=0;j<ns;j++) if(b[i]==RB(g_dict+1+j)) s=1; int st=i;
    if(s) i++; else for(;i<n&&b[i]!=' ';i++){ int q=0; for(int j=0;j<ns;j++) if(b[i]==RB(g_dict+1+j)) q=1; if(q) break; }
    u32 e=p+2+4*nw; ww(z,e,lookup(z,b+st,i-st)); wb(z,e+2,i-st); wb(z,e+3,st+1); nw++; }
  wb(z,p+1,nw); }

/* ---- the machine ---- */
static void call(Z*z,int n,u16*a){ if(a[0]==0){ STORE(0); return; } u32 r=a[0]*2; int sv=RB(z->pc); z->pc++;
  if(z->fp+1>=FRAMES){z->state=3;strcpy(z->err,"frames");return;} Frame*f=&z->fr[++z->fp]; f->ret=z->pc; f->store=sv; f->base=z->sp; f->self=r; int nl=RB(r); r++; f->nloc=nl;
  for(int i=0;i<nl;i++){ f->loc[i]=rw(z,r); r+=2; } for(int i=1;i<n&&i<=nl;i++) f->loc[i-1]=a[i]; z->pc=r; }

/* Read a byte, take it apart, do it, until the game wants a line. */
static void run(Z*z){
  u64 lim = z->steps + 20000000ULL; u16 a[8]; int n;
  while (z->state == 0) {
    if(++z->steps>lim){ z->state=3; strcpy(z->err,"too many steps"); return; }
    u32 pc0=z->pc; int types, cls, o; n=0;
    int op = RB(z->pc);        /* read a byte */
    z->pc++;                   /* and move on */
    /* fetch one of its things: a big number, a small number, or whatever is in a variable */
    #define OPER(t) do{ if((t)==0){ a[n++]=rw(z,z->pc); z->pc+=2; } else if((t)==1){ a[n++]=RB(z->pc); z->pc++; } \
                        else { int _v=RB(z->pc); z->pc++; a[n++]=getv(z,_v); } }while(0)
    if (op < 0x80) {           /* two things to work with */
      cls = 2; o = op & 31;    /* which of the 68? */
      OPER((op & 64) ? 2 : 1);
      OPER((op & 32) ? 2 : 1);
    }
    else if(op<0xB0){ cls=1; o=op&15; int t=(op>>4)&3; OPER(t); }
    else if(op<0xC0){ cls=0; o=op&15; }
    else { cls = (op&32)?3:2; o=op&31; types=RB(z->pc); z->pc++; for(int s=6;s>=0;s-=2){ int t=(types>>s)&3; if(t==3) break; OPER(t);} }
    if(cls==2) switch(o){
      case 1:{ int c=0; for(int i=1;i<n;i++) if(a[0]==a[i]) c=1; branch(z,c);} break;
      case 2: branch(z,(s16)a[0]<(s16)a[1]); break;
      case 3: branch(z,(s16)a[0]>(s16)a[1]); break;
      case 4:{ s16 v=peekv(z,a[0])-1; setv_inplace(z,a[0],v); branch(z,v<(s16)a[1]);} break;
      case 5:{ s16 v=peekv(z,a[0])+1; setv_inplace(z,a[0],v); branch(z,v>(s16)a[1]);} break;
      case 6: branch(z, a[0]? RB(oaddr(a[0])+4)==a[1] : 0==a[1]); break;
      case 7: branch(z,(a[0]&a[1])==a[1]); break;
      case 8: STORE(a[0]|a[1]); break;
      case 9: STORE(a[0]&a[1]); break;
      case 10: branch(z, a[0]? (RB(oaddr(a[0])+(a[1]>>3))>>(7-(a[1]&7)))&1 : 0); break;
      case 11: if(a[0]){ u32 x=oaddr(a[0])+(a[1]>>3); wb(z,x,RB(x)|(128>>(a[1]&7))); } break;
      case 12: if(a[0]){ u32 x=oaddr(a[0])+(a[1]>>3); wb(z,x,RB(x)&~(128>>(a[1]&7))); } break;
      case 13: setv_inplace(z,a[0],a[1]); break;
      case 14:                 /* put a thing into a thing */
        if (a[0] && a[1]) inserto(z, a[0], a[1]);
        break;
      case 15: STORE(rw(z,(u16)(a[0]+2*a[1]))); break;
      case 16: STORE(RB((u16)(a[0]+a[1]))); break;
      case 17:{ u32 p=a[0]?pfind(z,a[0],a[1]):0; u16 v; if(!p) v=rw(z,g_obj+2*(a[1]-1)); else { int l=(RB(p-1)>>5)+1; v = l==1?RB(p):rw(z,p);} STORE(v);} break;
      case 18: STORE(a[0]?pfind(z,a[0],a[1]):0); break;
      case 19:{ u16 v=0; if(a[0]){ if(a[1]==0) v=RB(props(z,a[0]))&31; else { u32 p=pfind(z,a[0],a[1]); if(p) v=RB(p+(RB(p-1)>>5)+1)&31; } } STORE(v);} break;
      case 20: STORE(a[0] + a[1]); break;
      case 21: STORE(a[0]-a[1]); break;
      case 22: STORE((u16)((s16)a[0]*(s16)a[1])); break;
      case 23: if(!a[1]) goto bad; STORE((u16)((s16)a[0]/(s16)a[1])); break;
      case 24: if(!a[1]) goto bad; STORE((u16)((s16)a[0]%(s16)a[1])); break;
      default: goto bad;
    } else if(cls==1) switch(o){
      case 0: branch(z,a[0]==0); break;
      case 1:{ u16 v=a[0]?RB(oaddr(a[0])+5):0; STORE(v); branch(z,v!=0);} break;
      case 2:{ u16 v=a[0]?RB(oaddr(a[0])+6):0; STORE(v); branch(z,v!=0);} break;
      case 3: STORE(a[0]?RB(oaddr(a[0])+4):0); break;
      case 4: STORE(a[0]?(RB(a[0]-1)>>5)+1:0); break;
      case 5: setv_inplace(z,a[0],peekv(z,a[0])+1); break;
      case 6: setv_inplace(z,a[0],peekv(z,a[0])-1); break;
      case 7: ztext(z,a[0],0); break;
      case 9: if(a[0]) unlinko(z,a[0]); break;
      case 10:{ u32 p=rw(z,oaddr(a[0])+7); if(RB(p)) ztext(z,p+1,0); } break;   /* object 0 prints rubbish, as in dfrotz */
      case 11: ret(z,a[0]); break;
      case 12: z->pc += (s16)a[0]-2; break;
      case 13: ztext(z,(u32)a[0]*2,0); break;
      case 14: STORE(peekv(z,a[0])); break;
      case 15: STORE(~a[0]); break;
      default: goto bad;
    } else if(cls==0) switch(o){
      case 0: ret(z,1); break;
      case 1: ret(z,0); break;
      case 2: z->pc=ztext(z,z->pc,0); break;
      case 3: z->pc=ztext(z,z->pc,0); outc(z,13); ret(z,1); break;
      case 4: break;
      case 5: case 6: branch(z,0); break;
      case 7: z->state=2; strcpy(z->err,"restart"); break;
      case 8: ret(z,z->st[--z->sp]); break;
      case 9: z->sp--; break;
      case 10: z->state=2; strcpy(z->err,"quit"); break;
      case 11: outc(z,13); break;
      case 12: break;
      case 13: branch(z,1); break;
      default: goto bad;
    } else switch(o){
      case 0: call(z,n,a); break;
      case 1: ww(z,(u16)(a[0]+2*a[1]),a[2]); break;
      case 2: wb(z,(u16)(a[0]+a[1]),a[2]); break;
      case 3:{ u32 p=pfind(z,a[0],a[1]); if(!p) goto bad; if((RB(p-1)>>5)==0) wb(z,p,a[2]); else ww(z,p,a[2]); } break;
      case 4: z->tbuf=a[0]; z->pbuf=a[1]; z->state=1; break;
      case 5: outc(z,a[0]); break;
      case 6: pnum(z,(s16)a[0]); break;
      case 7: z->pc=z->pc; if((s16)a[0]<=0){ STORE(0);} else { u32 save=z->pc; z->pc=pc0; u16 r=roll(z,a[0]); z->pc=save; STORE(r);} break;
      case 8: z->st[z->sp++]=a[0]; break;
      case 9:{ u16 v=z->st[--z->sp]; setv_inplace(z,a[0],v);} break;
      case 10: case 11: case 20: case 21: break;
      case 19:{ s16 v=a[0]; if(v==3){ o3tab[o3sp++]=a[1]; ww(z,a[1],0);} else if(v==-3){ if(o3sp) o3sp--; } else if(v==1) o1=1; else if(v==-1) o1=0; } break;
      default: goto bad;
    }
    continue;
    bad: z->state=3; snprintf(z->err,96,"bad op cls %d op %d at %x",cls,o,pc0); return;
  }
}

int zm_load(const char*path){ FILE*f=fopen(path,"rb"); if(!f) return -1; slen=fread(story,1,MAXSTORY,f); fclose(f); if(story[0]!=3) return -2;
  /* "This machine has a screen in two parts." Ours has none, but Frotz says so, too. See step2_frotz.py. */
  story[1] |= 0x20;
  dyn=(story[14]<<8)|story[15]; if(dyn>MAXDYN) return -3; g_glob=(story[12]<<8)|story[13]; g_obj=(story[10]<<8)|story[11]; g_dict=(story[8]<<8)|story[9]; g_abb=(story[24]<<8)|story[25]; return (int)slen; }
int zm_size(void){ return (int)sizeof(Z); }
Z*zm_new(int mode,u64 seed){ Z*z=calloc(1,sizeof(Z)); memcpy(z->mem,story,dyn); z->pc=(story[6]<<8)|story[7]; zm_seed(z,mode,seed); return z; }
void zm_free(Z*z){ free(z); }
void zm_copy(Z *to, const Z *from) {
  memcpy(to, from, sizeof(Z));
}
/* one turn: hand in the typed line, run until the next question; text comes back through zm_out() */
int zm_step(Z*z,const char*line){ on=0; o3sp=0; o1=1; z->nlog=0; if(z->state>=2) return z->state; if(z->state==1){ if(!line) return 1; feed(z,line); z->state=0; } run(z); out[on]=0; return z->state; }
const char*zm_out(void){ return out; }
const char*zm_err(Z*z){ return z->err; }
int zm_rb(Z*z,int a){ return RB((u32)a); }
int zm_global(Z*z,int g){ return (s16)rw(z,g_glob+2*g); }
int zm_parent(Z*z,int o){ return RB(oaddr(o)+4); }
int zm_child(Z*z,int o){ return RB(oaddr(o)+6); }
int zm_sibling(Z*z,int o){ return RB(oaddr(o)+5); }
int zm_attr(Z*z,int o,int k){ return (RB(oaddr(o)+(k>>3))>>(7-(k&7)))&1; }
void zm_setattr(Z*z,int o,int k,int v){ u32 x=oaddr(o)+(k>>3); u8 m=128>>(k&7); wb(z,x,v?RB(x)|m:RB(x)&~m); }
int zm_prop(Z*z,int o,int p){ u32 a=pfind(z,o,p); if(!a) return (s16)rw(z,g_obj+2*(p-1)); return (RB(a-1)>>5)==0?RB(a):(s16)rw(z,a); }
int zm_propaddr(Z*z,int o,int p){ return pfind(z,o,p); }
void zm_move(Z*z,int o,int d){ if(d) inserto(z,o,d); else unlinko(z,o); }
int zm_nlog(Z*z){ return z->nlog; }
Roll*zm_log(Z*z){ return z->log; }
int zm_objname(Z*z,int o,char*b){ int save=on; char keep[256]; memcpy(keep,out,256); on=0; { u32 p=rw(z,oaddr(o)+7); if(RB(p)) ztext(z,p+1,0); } int k=on; memcpy(b,out,k); b[k]=0; memcpy(out,keep,256); on=save; return k; }
