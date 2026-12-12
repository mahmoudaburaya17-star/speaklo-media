import sys;sys.path.insert(0,'/home/claude/gen')
import os
from fx import *
import word2,dialogue2,yt_version as Y
R='/home/claude/speaklo-media/'
CTA=("اعمل لايك","وابعتها لصاحبك","واكتب جملتك في الكومنتات")
def W(w,ipa,mean,ex,exar,em,col,dark,slug):
    word2.make("كلمة اليوم",("بتقولها كل يوم","وفاهمها صح؟"),"Do you know what this word means?",w,ipa,mean,ex,exar,em,col,dark,CTA,"Like, and send it to a friend!",R+f'reels/raw_word_{slug}.mp4',tmp=f"/tmp/w_{slug}")
W("forget","/fɚˈɡɛt/","ينسى","I forget his name.","أنا نسيت اسمه.","🤷",CORAL,False,"forget")
W("visit","/ˈvɪzət/","يزور","She is visiting her aunt.","هي بتزور عمتها.","🏠",MINT,True,"visit")
W("choose","/tʃuːz/","يختار","Please choose a color.","من فضلك اختار لون.","🎨",YEL,True,"choose")
L1=[(0,"Hi! I would like to get a library card.","أهلاً! عايزة أطلع كارت مكتبة."),
(1,"Sure. Do you have an ID?","طبعًا. معاكي بطاقة؟"),
(0,"Yes, here you are.","أيوه، اتفضل."),
(1,"You can borrow five books for two weeks.","تقدري تستعيري خمس كتب لمدة أسبوعين."),
(0,"Great. Where can I find the English books?","تمام. ألاقي الكتب الإنجليزي فين؟"),
(1,"They are on the second floor.","في الدور التاني.")]
dialogue2.make("محادثة في المكتبة","At the library",("رايح","المكتبة؟"),"Going to the library? Listen to this conversation!",L1,CTA,"Like, and send it to a friend!",R+'reels/raw_dialogue_library.mp4',tmp="/tmp/d_lib")
L2=[(1,"Hello! I would like to order a pizza, please.","أهلاً! عايز أطلب بيتزا لو سمحت."),
(0,"Sure. What size do you want?","طبعًا. عايز أي حجم؟"),
(1,"A large one with cheese.","كبيرة بالجبنة."),
(0,"Would you like anything to drink?","تحب تشرب حاجة؟"),
(1,"Yes, two bottles of water.","أيوه، إزازتين مياه."),
(0,"It will be ready in thirty minutes.","هتكون جاهزة في تلاتين دقيقة.")]
dialogue2.make("محادثة: طلب بيتزا","Ordering pizza",("عايز","تطلب أكل؟"),"Do you want to order food? Listen to this conversation!",L2,CTA,"Like, and send it to a friend!",R+'reels/raw_dialogue_pizza.mp4',tmp="/tmp/d_pizza")
os.makedirs(R+'reels/yt',exist_ok=True)
for kind,slug in (("word","forget"),("dialogue","library"),("word","visit"),("dialogue","pizza"),("word","choose")):
    raw=f"raw_{kind}_{slug}";n=f"2026-12-13_{kind}_{slug}"
    Y.make(R+'reels/'+raw+".mp4",R+'reels/'+n+"_fb.mp4",tmp="/tmp/ytf_"+n,mode="fb")
    Y.make(R+'reels/'+raw+".mp4",R+'reels/yt/'+n+"_yt.mp4",tmp="/tmp/yty_"+n,mode="yt")
