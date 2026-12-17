"""Bezier curve plotter."""
def cubic(p0,p1,p2,p3,t):
    mt=1-t
    return tuple(mt**3*p0[i]+3*mt*mt*t*p1[i]+3*mt*t*t*p2[i]+t**3*p3[i] for i in (0,1))
def points(p0,p1,p2,p3,n=100): return [cubic(p0,p1,p2,p3,i/n) for i in range(n+1)]
def length(pts): return sum(((b[0]-a[0])**2+(b[1]-a[1])**2)**0.5 for a,b in zip(pts,pts[1:]))
def plot(pts,w=61,h=17):
    grid=[[" "]*w for _ in range(h)]
    for x,y in pts:
        cx=min(w-1,max(0,int(x*(w-1)))); cy=min(h-1,max(0,int((1-y)*(h-1)))); grid[cy][cx]="*"
    return "\n".join("".join(r) for r in grid)
def demo():
    pts=points((0,0),(0.2,1),(0.8,1),(1,0))
    print(plot(pts)); print("Approx length:",round(length(pts),3))
    print("Midpoint:",tuple(round(v,3) for v in cubic((0,0),(0.2,1),(0.8,1),(1,0),0.5)))
if __name__=="__main__": demo()
