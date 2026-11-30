def forecast(observations,horizon):
    ts=[p[0] for p in observations]; mean=sum(ts)/len(ts); denom=sum((t-mean)**2 for t in ts)
    if not denom: raise ValueError('Distinct timestamps required')
    out=[]
    for axis in (1,2,3):
        ys=[p[axis] for p in observations]; avg=sum(ys)/len(ys); slope=sum((t-mean)*(y-avg) for t,y in zip(ts,ys))/denom; out.append(avg+slope*(ts[-1]+horizon-mean))
    return tuple(out)
def demo():
    p=forecast([(0,0,0,100),(1,10,5,100),(2,20,10,100)],3); assert p==(50,25,100); print(p)

if __name__ == "__main__":
    demo()
