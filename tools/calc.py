#!/usr/bin/env python3
"""由原文公開的個案數重算指標（原文 p.2–3 的八個格子）。輸出 sources/calc.txt，供 wiki 以 [calc] 引用。"""
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 主模型對／錯 × EMM 是否全體一致
P=dict(ok_full=632,ok_part=151,bad_full=117,bad_part=415)   # 真的有出血
N=dict(ok_full=847,ok_part=697,bad_full=21,bad_part=39)     # 真的沒出血
nP,nN=sum(P.values()),sum(N.values()); T=nP+nN
o=[]; pc=lambda a,b:f"{100*a/b:.1f}%"
tp,tn=P['ok_full']+P['ok_part'],N['ok_full']+N['ok_part']; fn,fp=nP-tp,nN-tn
o+=[f"有出血 {nP}，沒出血 {nN}，合計 {T}",f"主模型敏感度 {tp}/{nP} = {pc(tp,nP)}",f"主模型特異度 {tn}/{nN} = {pc(tn,nN)}",f"主模型準確度 {tp+tn}/{T} = {pc(tp+tn,T)}",
 f"主模型錯誤 {fn+fp}：漏掉出血 {fn}，誤報 {fp}",f"全體一致卻錯 {P['bad_full']+N['bad_full']}/{fn+fp} = {pc(P['bad_full']+N['bad_full'],fn+fp)} 的錯誤；占全部 {pc(P['bad_full']+N['bad_full'],T)}",
 f"漏掉的出血中，五個子模型也全漏 {P['bad_full']}/{fn} = {pc(P['bad_full'],fn)}",f"「全體一致說沒出血」共 {N['ok_full']+P['bad_full']} 例，其中 {P['bad_full']} 例其實有出血 = {pc(P['bad_full'],N['ok_full']+P['bad_full'])}"]
se,sp,a,b=tp/nP,tn/nN,P['bad_full']/nP,N['ok_full']/nN
# 原文 Fig.4：陰性預測、低信心組占全部的 % 與其中主模型的準確度
F={30:(3.31,.32),15:(2.40,.53),5:(1.77,.79)}
for q,(share,acc) in F.items():
    p=q/100; miss=1000*p*(1-se); sil=1000*p*a; rec=10*share*(1-acc)
    o.append(f"盛行率 {q}%：每 1000 例漏掉 {miss:.1f}；覆核紅燈陰性可找回 {rec:.1f}（{100*rec/miss:.0f}%）；綠燈放行的漏診 {sil:.1f}；基準 NPV {100*sp*(1-p)/(sp*(1-p)+(1-se)*p):.1f}%，綠燈 NPV {100*b*(1-p)/(b*(1-p)+a*p):.1f}%；PPV {100*se*p/(se*p+(1-sp)*(1-p)):.1f}%")
o.append(f"誤報中，五個子模型也全錯 {N['bad_full']}/{fp} = {pc(N['bad_full'],fp)}")
p=.05; eb=P['bad_full']/nP*p+N['bad_full']/nN*(1-p); ea=(1-se)*p+(1-sp)*(1-p); o.append(f"盛行率 5% 時，沉默失敗占所有錯誤 {100*eb/ea:.1f}%")
# 盛行率 5%、陰性預測：原規則（Fig.4）與放寬規則（Supp. Fig.7）每 1000 例的覆核數與可找回數
for n,share,fa in (("原規則",1.77,1.40),("放寬規則",13.45,12.48)): o.append(f"{n}：每 1000 例覆核 {10*share:.1f}，白看 {10*fa:.1f}，可找回 {10*(share-fa):.1f}")
q=.3/1.3; o.append(f"照原文文字的抽樣公式，盛行率是 {100*q:.1f}%，PPV {100*se*q/(se*q+(1-sp)*(1-q)):.1f}%；真正 30% 時 PPV 是 87.2%，與 Fig.4a 的 0.87 相符")
s="\n".join(o); open(os.path.join(R,"sources","calc.txt"),"w",encoding="utf-8").write(s+"\n"); print(s)
