#def recx(n)

def recx(x,n):
    if x == n:
        print(x)
        return
    else:
        print(x)
        recx(x+1,n)

recx(1,5)


"""
int n=1;
for(int x=5; x>=n; x=x-1){
console.WriteLine(x);
}
5
4
3
2
1
"""