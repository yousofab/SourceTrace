/* Native Windows x64 launcher for the adjacent offline document. */
typedef unsigned short W;
typedef unsigned int U;
typedef long long L;
extern U GetModuleFileNameW(void*, W*, U);
extern L ShellExecuteW(void*, const W*, const W*, const W*, const W*, int);
extern int MessageBoxW(void*,const W*,const W*,U);
extern __attribute__((noreturn)) void ExitProcess(U);
extern W path[32768],file[],verb[],msg[],title[];
void start(void){
    U n=GetModuleFileNameW(0,path,32768);
    if(n && n<32750){
        while(n && path[n-1]!=92)n--;
        if(n){
            for(U k=0;k<11;k++)path[n+k]=file[k];
            if(ShellExecuteW(0,verb,path,0,0,1)>32)ExitProcess(0);
        }
    }
    MessageBoxW(0,msg,title,16);
    ExitProcess(1);
}
