import sys;sys.path.insert(0,'/home/claude/gen')
import os
from fx import *
import word2,dialogue2,yt_version as Y
R='/home/claude/speaklo-media/'
CTA=("اعمل لايك","وابعتها لصاحبك","واكتب جملتك في الكومنتات")
word2.make("كلمة اليوم",("بتقولها كل يوم","وفاهمها صح؟"),"Do you know what this word means?","remember","/rɪˈmɛmbər/","يفتكر","Do you remember me?","فاكرني؟","🧠",MINT,True,CTA,"Like, and send it to a friend!",R+'reels/raw_word_remember.mp4',tmp="/tmp/w_remember")
word2.make("كلمة اليوم",("بتقولها كل يوم","وفاهمها صح؟"),"Do you know what this word means?","prepare","/prɪˈpɛr/","يجهّز","I prepare breakfast every morning.","أنا بجهّز الفطار كل صباح.","🍳",CORAL,False,CTA,"Like, and send it to a friend!",R+'reels/raw_word_prepare.mp4',tmp="/tmp/w_prepare")
L1=[(0,"Hello! I would like a haircut, please.","أهلاً! عايزة قصة شعر لو سمحت."),
(1,"Sure. How short do you want it?","طبعًا. عايزاه قد إيه قصير؟"),
(0,"Just a little shorter, about two centimeters.","شوية بس، حوالي اتنين سنتي."),
(1,"No problem. Please sit here.","مفيش مشكلة. اتفضلي اقعدي هنا."),
(0,"How long will it take?","هياخد وقت قد إيه؟"),
(1,"About twenty minutes.","حوالي عشرين دقيقة.")]
dialogue2.make("محادثة في الكوافير","At the hair salon",("رايح","الكوافير؟"),"Going to the hair salon? Listen to this conversation!",L1,CTA,"Like, and send it to a friend!",R+'reels/raw_dialogue_salon.mp4',tmp="/tmp/d_salon")
L2=[(1,"Hi! I would like to rent a car for three days.","أهلاً! عايز أأجّر عربية لمدة تلات أيام."),
(0,"Of course. Do you have a driver's license?","طبعًا. معاك رخصة قيادة؟"),
(1,"Yes, here it is.","أيوه، اتفضل."),
(0,"Great. Do you want a small car or a big one?","تمام. عايز عربية صغيرة ولا كبيرة؟"),
(1,"A small one, please. How much is it per day?","صغيرة لو سمحت. بكام في اليوم؟"),
(0,"It is forty dollars per day.","بأربعين دولار في اليوم.")]
dialogue2.make("محادثة: تأجير عربية","Renting a car",("عايز","تأجّر عربية؟"),"Do you want to rent a car? Listen to this conversation!",L2,CTA,"Like, and send it to a friend!",R+'reels/raw_dialogue_rent_car.mp4',tmp="/tmp/d_rent")
os.makedirs(R+'reels/yt',exist_ok=True)
for raw,n in (("raw_word_remember","2026-12-09_word_remember"),("raw_word_prepare","2026-12-09_word_prepare"),("raw_dialogue_salon","2026-12-09_dialogue_salon"),("raw_dialogue_rent_car","2026-12-09_dialogue_rent_car")):
    Y.make(R+'reels/'+raw+".mp4",R+'reels/'+n+"_fb.mp4",tmp="/tmp/ytf_"+n,mode="fb")
    Y.make(R+'reels/'+raw+".mp4",R+'reels/yt/'+n+"_yt.mp4",tmp="/tmp/yty_"+n,mode="yt")
