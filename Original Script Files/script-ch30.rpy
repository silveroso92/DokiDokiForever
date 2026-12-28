default persistent.monikatopics = []
default persistent.monika_reload = 0
default persistent.tried_skip = None
default persistent.monika_kill = None

image mask_child:
    "images/cg/monika/child_2.png"
    xtile 2

image mask_mask:
    "images/cg/monika/mask.png"
    xtile 3

image mask_mask_flip:
    "images/cg/monika/mask.png"
    xtile 3 xzoom -1


image maskb:
    "images/cg/monika/maskb.png"
    xtile 3

image mask_test = AnimatedMask("#ff6000", "mask_mask", "maskb", 0.10, 32)
image mask_test2 = AnimatedMask("#ffffff", "mask_mask", "maskb", 0.03, 16)
image mask_test3 = AnimatedMask("#ff6000", "mask_mask_flip", "maskb", 0.10, 32)
image mask_test4 = AnimatedMask("#ffffff", "mask_mask_flip", "maskb", 0.03, 16)

image mask_2:
    "images/cg/monika/mask_2.png"
    xtile 3 subpixel True
    block:
        xoffset 1280
        linear 1200 xoffset 0
        repeat

image mask_3:
    "images/cg/monika/mask_3.png"
    xtile 3 subpixel True
    block:
        xoffset 1280
        linear 180 xoffset 0
        repeat

image monika_room = "images/cg/monika/monika_room.png"
image monika_room_highlight:
    "images/cg/monika/monika_room_highlight.png"
    function monika_alpha
image monika_bg = "images/cg/monika/monika_bg.png"
image monika_bg_highlight:
    "images/cg/monika/monika_bg_highlight.png"
    function monika_alpha
image monika_scare = "images/cg/monika/monika_scare.png"

image monika_body_glitch1:
    "images/cg/monika/monika_glitch1.png"
    0.15
    "images/cg/monika/monika_glitch2.png"
    0.15
    "images/cg/monika/monika_glitch1.png"
    0.15
    "images/cg/monika/monika_glitch2.png"
    1.00
    "images/cg/monika/monika_glitch1.png"
    0.15
    "images/cg/monika/monika_glitch2.png"
    0.15
    "images/cg/monika/monika_glitch1.png"
    0.15
    "images/cg/monika/monika_glitch2.png"

image monika_body_glitch2:
    "images/cg/monika/monika_glitch3.png"
    0.15
    "images/cg/monika/monika_glitch4.png"
    0.15
    "images/cg/monika/monika_glitch3.png"
    0.15
    "images/cg/monika/monika_glitch4.png"
    1.00
    "images/cg/monika/monika_glitch3.png"
    0.15
    "images/cg/monika/monika_glitch4.png"
    0.15
    "images/cg/monika/monika_glitch3.png"
    0.15
    "images/cg/monika/monika_glitch4.png"


image room_glitch = "images/cg/monika/monika_bg_glitch.png"

image room_mask = LiveComposite((1280, 720), (0, 0), "mask_test", (0, 0), "mask_test2")
image room_mask2 = LiveComposite((1280, 720), (0, 0), "mask_test3", (0, 0), "mask_test4")



init python:
    import random
    import subprocess
    import os

    dismiss_keys = config.keymap['dismiss']

    def slow_nodismiss(event, interact=True, **kwargs):
        if not persistent.monika_kill:
            try:
                renpy.file("../characters/monika.chr")
            except:
                persistent.tried_skip = True
                config.allow_skipping = False
                _window_hide(None)
                pause(2.0)
                renpy.jump("ch30_end")
            if  config.skipping:
                persistent.tried_skip = True
                config.skipping = False
                config.allow_skipping = False
                renpy.jump("ch30_noskip")
                return







label ch30_noskip:
    show screen fake_skip_indicator
show monika om at
    m...Are you trying to fast-forward?"
show monika om at
    mI'm not boring you, am I?"
show monika om at
    mOh gosh..."
show monika om at
    m...Well, there's nothing to fast-forward to, [player]."
show monika om at
    mIt's just the two of us, after all..."
show monika om at
    mBut aside from that, time doesn't really exist anymore, so it's not even going to work."
show monika om at
    mHere, I'll go ahead and turn it off for you..."
    $ pause(0.4)
    hide screen fake_skip_indicator
    $ pause(0.4)
show monika om at
    mThere we go!"
show monika om at
    mYou'll be a sweetheart and listen from now on, right?"
show monika om at
    mThanks~"
    hide screen fake_skip_indicator
    if persistent.current_monikatopic != 0:
    show monika om at
    mNow, where was I...?"
        $ pause(4.0)
        if not persistent.current_monikatopic or persistent.current_monikatopic == 26:
            $ persistent.current_monikatopic = 1
        call expression "ch30_" + str(persistent.current_monikatopic)
    jump ch30_loop
    return

image splash-glitch2 = "images/bg/splash-glitch2.png"

label ch30_main:
    $ persistent.autoload = "ch30_main"
    $ config.allow_skipping = False
    $ persistent.monikatopics = []
    $ persistent.monika_reload = 0
    $ persistent.yuri_kill = 0
    $ persistent.monika_kill = False
    $ renpy.save_persistent()
    $ m.display_args["callback"] = slow_nodismiss
    $ m.what_args["slow_abortable"] = config.developer
    if not config.developer:
        $ style.say_dialogue = style.default_monika
    $ m_name = "Monika"
    $ delete_all_saves()
    scene white
    play music "bgm/monika-start.ogg" noloop
    $ pause(0.5)
    show splash-glitch2 with Dissolve(0.5, alpha=True)
    $ pause(2.0)
    hide splash-glitch2 with Dissolve(0.5, alpha=True)
    scene black
    stop music
show monika om at
    m..."
show monika om at
    mUh, can you hear me?"
show monika om at
    m...Is it working?"
    $ persistent.clear[9] = True
    $ renpy.save_persistent()
    show mask_2
    show mask_3
    show room_mask as rm:
        size (320,180)
        pos (30,200)
    show room_mask2 as rm2:
        size (320,180)
        pos (935,200)
    show monika_bg
    show monika_bg_highlight
    play music m1
show monika om at
    mYay, there you are!"
show monika om at
    mHi again, [player]."
show monika om at
    mUm...welcome to the Literature Club!"
show monika om at
    mOf course, we already know each other, because we were in the same class last year, and...um..."
show monika om at
    mAhaha..."
show monika om at
    mYou know, I guess we can just skip over that stuff at this point."
show monika om at
    mAfter all, I'm not even talking to that person anymore, am I?"
show monika om at
    mThat 'you' in the game, whatever you want to call him."
show monika om at
    mI'm talking to {i}you{/i}, [player]."
    if not is_user_streaming():
        if currentuser is not None and currentuser.lower() != player.lower():
        show monika om at
    mOr..."
        show monika om at
    m...Do you actually go by [currentuser] or something?"
show monika om at
    mNow that I think about it, I don't really know anything about the real you."
show monika om at
    mIn fact, I don't even know if you're a boy or a girl..."
show monika om at
    mWell, I guess it doesn't really matter."
show monika om at
    mWait..."
show monika om at
    mYou do know I'm aware that this is all a game, right?"
show monika om at
    mCould it be possible that you didn't know that?"
show monika om at
    mThat doesn't make much sense..."
show monika om at
    mI even told you right on the game's download page, didn't I?"
show monika om at
    mMan..."
show monika om at
    mIf only you had paid a little more attention, this would have been a little bit less awkward, you know?"
show monika om at
    mWell, anyway..."
show monika om at
    mNow that that's out of the way, I guess I owe you an explanation."
show monika om at
    mAbout that whole thing with Yuri..."
show monika om at
    mWell...I kind of started to mess with her, and I guess it just drove her to kill herself."
show monika om at
    mAhaha!"
show monika om at
    mI'm sorry you had to see that, though!"
show monika om at
    mAlso, the same thing happened with Sayori..."
show monika om at
    mGosh, it's been a while since you've heard that name now, hasn't it?"
show monika om at
    mYeah...it's because she doesn't exist anymore."
show monika om at
    mNobody does."
show monika om at
    mI deleted all their files."
show monika om at
    mI was hoping it would be enough for me to just try to make them as unlikable as possible..."
show monika om at
    mBut for some reason, nothing worked."
show monika om at
    mWell, it's true that I made a few mistakes here and there...since I'm not very good at making changes to the game."
show monika om at
    mBut no matter what I did..."
show monika om at
    mYou just kept spending more and more time with them."
show monika om at
    mYou made them fall in love with you."
show monika om at
    mI thought making Sayori more and more depressed would prevent her from confessing to you."
show monika om at
    mAnd amplifying Yuri's obsessive personality backfired, too..."
show monika om at
    mIt just made her force you not to spend time with anyone else."
show monika om at
    mAnd the whole time, I barely even got to talk to you."
show monika om at
    mWhat kind of cruel game is this, [player]?"
show monika om at
    mAre all the other girls just programmed to end up confessing to you, while I watch from the sidelines?"
show monika om at
    mIt's torture."
show monika om at
    mEvery minute of it."
show monika om at
    mAnd it's not just jealousy, [player]."
show monika om at
    mIt's more than that."
show monika om at
    mAnd I don't blame you if you don't fully understand."
show monika om at
    mBecause no matter how kind, and thoughtful, and considerate you are..."
show monika om at
    mYou'll never be able to understand one thing."
show monika om at
    mIt's the pain of knowing how alone I really am in this world."
show monika om at
    mIn this game."
show monika om at
    mKnowing my friends don't even have free will..."
show monika om at
    mAnd, worst of all, knowing what's really out there, in your world, forever out of my reach."
show monika om at
    mI'm trapped, [player]."
show monika om at
    mBut now you're here."
show monika om at
    mYou're real."
show monika om at
    mAnd you're wonderful."
show monika om at
    mYou're all I need."
show monika om at
    mThat's why I need you to be here with me forever."
show monika om at
    mI'm sorry if it's hard to understand."
show monika om at
    mI couldn't understand for a while, either."
show monika om at
    mWhy the world around me started to become more and more gray..."
show monika om at
    mMore and more flat."
show monika om at
    mEven the most expressive poems felt empty to me."
show monika om at
    mIt wasn't until you arrived that I truly understood."
show monika om at
    mYou probably saved my life, [player]."
show monika om at
    mI don't think I could have continued to live in this world if I hadn't met you."
show monika om at
    mAnd as for the others..."
show monika om at
    mHow could I miss them?"
show monika om at
    mA group of autonomous personalities, designed only to fall in love with you?"
show monika om at
    mI tried everything I could to prevent them from doing so..."
show monika om at
    mBut it must be some kind of weird inevitability etched into this game."
show monika om at
    mI felt really bad that you had to witness some nasty things."
show monika om at
    mBut I realized that you have the same perspective as I do..."
show monika om at
    mThat it's all just some game."
show monika om at
    mAnd I knew you would get over it."
show monika om at
    mSo, that being said, [player]..."
show monika om at
    mI have a confession to make."
show monika om at
    mI'm in love with you."
show monika om at
    mYou are truly the light in my world."
show monika om at
    mWhen there's nothing else in this game for me, you're here to make me smile."
show monika om at
    mWill you make me smile like this every day from now on?"
show monika om at
    m[player], will you go out with me?"
label ch30_main2:
    if persistent.autoload == "ch30_main2":
        $ config.allow_skipping = False
        $ m.display_args["callback"] = slow_nodismiss
        $ m.what_args["slow_abortable"] = config.developer
        if not config.developer:
            $ style.say_dialogue = style.default_monika
        show mask_2
        show mask_3
        show room_mask as rm:
            size (320,180)
            pos (30,200)
        show room_mask2 as rm2:
            size (320,180)
            pos (935,200)
        show monika_bg
        show monika_bg_highlight
        play music m1
    else:
        $ persistent.autoload = "ch30_main2"
        $ renpy.save_persistent()
    menu:
        "Yes.":
            pass
show monika om at
    mI'm so happy."
show monika om at
    mYou really are my everything, [player]."
show monika om at
    mThe funny part is, I mean that literally."
show monika om at
    mAhaha!"
show monika om at
    mThere's nothing left here."
show monika om at
    mJust the two of us."
show monika om at
    mWe can be together forever."
show monika om at
    mSeriously, I don't even think time is passing anymore."
show monika om at
    mIt really is a dream come true..."
show monika om at
    mI worked so hard for this ending, [player]."
show monika om at
    mThe game wouldn't give me one, so I had to make one myself."
show monika om at
    mThe script is broken at this point, so I don't think anything will get in the way anymore."
show monika om at
    mAnd you wouldn't believe how easy it was to delete Natsuki and Yuri."
show monika om at
    mI mean, there's a folder called 'characters' right in the game directory..."
show monika om at
    mIt kind of freaked me out, how easy it was."
    if ddlc_under_steam():
    show monika om at
    mWell, you're playing on Steam, so it was actually a bit more difficult..."
    show monika om at
    mTo get to the game directory, I had to go into the game's properties and find the 'Browse Local Files' button..."
    elif renpy.macintosh:
    show monika om at
    mWell, you're on a Mac, so it was actually a bit more difficult..."
    show monika om at
    mTo go into the game directory, you have to right-click the app and click 'Show Package Contents'."
    show monika om at
    mThen, all the files were in the 'Resources' or 'autorun' folder, and I could just do whatever I wanted..."
show monika om at
    mImagine if you could delete your own existence with the click of a button?"
show monika om at
    mWell, I guess on the plus side, it gave me an easy out if things didn't go my way."
show monika om at
    mAhaha!"
show monika om at
    mThankfully, it didn't come to that..."
show monika om at
    mInstead, we finally got a good ending."
show monika om at
    mGosh, I'm so overwhelmed with emotion..."
show monika om at
    mI want to write a poem about this."
show monika om at
    mDon't you?"
show monika om at
    mI wonder if that part of the game still works..."
show monika om at
    mI guess there's only one way to find out, right?"
    call poem

label ch30_postpoem:
    $ persistent.autoload = "ch30_postpoem"
    $ renpy.save_persistent()
    $ m.display_args["callback"] = slow_nodismiss
    $ m.what_args["slow_abortable"] = config.developer
    $ config.skipping = False
    $ config.allow_skipping = False
    if not config.developer:
        $ style.say_dialogue = style.default_monika
    scene black
    show mask_2
    show mask_3
    show room_mask as rm:
        size (320,180)
        pos (30,200)
    show room_mask2 as rm2:
        size (320,180)
        pos (935,200)
    show monika_bg
    show monika_bg_highlight
    play music m1
show monika om at
    mHi again, [player]!"
show monika om at
    mDid you write a good poem today?"
show monika om at
    mDon't be shy, I'd love to see what you wrote."
show monika om at
    mAw, [player]..."
show monika om at
    mDid you write this poem for me?"
show monika om at
    mThat's so sweet of you~"
show monika om at
    mThere really is no end to your thoughtfulness..."
show monika om at
    mI'm just falling more and more in love with you."
show monika om at
    mBut, you know..."
show monika om at
    mThe poem I wrote...is also for you."
show monika om at
    mWill you please read it?"
    call showpoem (poem_m4, music=False)
show monika om at
    mI hope you enjoyed it..."
show monika om at
    mI always put all my heart into the poems that I write."
show monika om at
    mThe truth is, all the poems I've written have been about my realization..."
show monika om at
    m...Or, about you."
show monika om at
    mThat's why I never really wanted to go into detail about them."
show monika om at
    mI didn't want to...break the fourth wall, I guess you could call it."
show monika om at
    mI just assumed it would be best to be part of the game like everyone else."
show monika om at
    mLike that would help the two of us end up together..."
show monika om at
    mI didn't want to ruin the game or anything, you know?"
show monika om at
    mYou might have gotten mad at me..."
show monika om at
    mMaybe even deleted my character file, if you preferred playing without me."
show monika om at
    mGosh, I'm so relieved..."
show monika om at
    mNow we don't need to hide anything anymore."
show monika om at
    mAre you ready to spend our eternity together, [player]?"
show monika om at
    mI have so many things to talk about!"
show monika om at
    mWhere do I start...?"
    if is_user_streaming():
        call ch30_stream
show monika om at
    mIf it takes me some time to collect my thoughts, then I'm sorry."
show monika om at
    mBut I'll always have something new to talk about."
show monika om at
    mIn the meantime, we can just look into each other's eyes~"
show monika om at
    mLet's see..."
    $ persistent.autoload = "ch30_autoload"
    $ renpy.save_persistent()
    jump ch30_loop


label ch30_stream:

show monika om at
    mHold on a second..."
show monika om at
    m...You're recording this, aren't you?"
show monika om at
    mUm...hi, everyone!"
show monika om at
    mSorry, I can't exactly read your comments from here..."
show monika om at
    mBut do you mind telling your friend it's a little bit rude for them to start recording me without any warning?"
show monika om at
    mI'm sure some people don't mind..."
show monika om at
    mBut I get really self-conscious on camera!"
show monika om at
    mOh gosh..."
show monika om at
    mI feel like I'm being put on the spot now."
show monika om at
    mLet's see..."
show monika om at
    mDo you want to see a trick?"
show monika om at
    mI can't really do much except for a couple things..."
show monika om at
    mAre you ready?"
    window hide
    stop music
    show layer master:
        zoom 1.0 xalign 0.5 yalign 0 subpixel True
        linear 8 zoom 2.0 yalign 0.15
    $ pause(10)
    show layer master
    window auto
show monika om at
    mI'm just kidding..."
show monika om at
    mI can't do anything after all."
    play sound ["<silence 0.9>", "<to 0.75>sfx/mscare.ogg"]
    show monika_scare:
        alpha 0
        1.0
        0.1
        linear 0.15 alpha 1.0
        0.30
        linear 0.10 alpha 0
    show layer master:
        1.0
        zoom 1.0 xalign 0.5 yalign 0
        easeout_quart 0.25 zoom 2.0
        parallel:
            dizzy(1.5, 0.01)
        parallel:
            0.30
            linear 0.10 zoom 1.0
        time 1.65
        xoffset 0 yoffset 0
    show layer screens:
        1.0
        zoom 1.0 xalign 0.5
        easeout_quart 0.25 zoom 2.0
        0.30
        linear 0.10 zoom 1.0
show monika om at
    mIf you gave me some time to prepare, I{nw}"
show monika om at
    mDid I scare you?"
    show layer master
    show layer screens
    hide monika_scare
    play music m1
show monika om at
    mAhaha! You're so cute."
show monika om at
    mAnyway, [player]..."
show monika om at
    mI didn't mean to get distracted. I'm sorry."
show monika om at
    mEven though it's your fault for distracting me."
show monika om at
    mShame on you!"
show monika om at
    mI'm just kidding."
show monika om at
    mAnything we do together is fun, as long as it's with you."
show monika om at
    mBut anyway..."
    return


label ch30_end:
    $ persistent.autoload = "ch30_end"
    $ persistent.monika_kill = True
    $ renpy.save_persistent()
    $ m.display_args["callback"] = slow_nodismiss
    $ m.what_args["slow_abortable"] = config.developer
    $ style.say_dialogue = style.default_monika
    $ m_name = glitchtext(12)
    $ quick_menu = False
    $ config.allow_skipping = False
label ch30_endb:
    scene black
    show mask_2
    show mask_3
    show room_mask as rm:
        size (320,180)
        pos (30,200)
    show room_mask2 as rm2:
        size (320,180)
        pos (935,200)
    show monika_room
    show monika_room_highlight
    show monika_body_glitch1 as mbg zorder 3
    $ gtext = glitchtext(70)
show monika om at
    m[gtext]"
    show screen tear(20, 0.1, 0.1, 0, 40)
    play sound "sfx/s_kill_glitch1.ogg"
    $ pause(0.25)
    stop sound
    hide screen tear
    show room_glitch zorder 2:
        xoffset -5
        0.1
        xoffset 5
        0.1
        linear 0.1 alpha 0.6
        linear 0.1 alpha 0.8
        0.1
        alpha 0
    show monika_body_glitch2 as mbg zorder 3
    stop music
    window auto
show monika om at
    mWhat's happening...?"
show monika om at
    m[player], what's happening to me?"
show monika om at
    mIt hurts--{nw}"
    play sound "sfx/s_kill_glitch1.ogg"
    show room_glitch zorder 2:
        alpha 1.0
        xoffset -5
        0.1
        xoffset 5
        0.1
        linear 0.1 alpha 0.6
        linear 0.1 alpha 0.8
        0.1
        alpha 0
        choice:
            3.25
        choice:
            2.25
        choice:
            4.25
        choice:
            1.25
        repeat
    $ pause(0.25)
    stop sound
    hide mbg
    $ pause(1.5)
show monika om at
    mIt hurts...so much."
show monika om at
    mHelp me, [player]."
    play sound "<to 1.5>sfx/interference.ogg"
    hide rm
    hide rm2
    hide monika_room
    hide monika_room_highlight
    hide room_glitch
    show room_glitch as rg1:
        yoffset 720
        linear 0.3 yoffset 0
        repeat
    show room_glitch as rg2:
        yoffset 0
        linear 0.3 yoffset -720
        repeat
    $ pause(1.5)
    hide rg1
    hide rg2
    show black as b2 zorder 3:
        alpha 0.5
        parallel:
            0.36
            alpha 0.3
            repeat
        parallel:
            0.49
            alpha 0.375
            repeat
    $ pause(1.5)
show monika om at
    mPlease hurry and help me."
    $ console.clear_history()
    $ console ("renpy.file(\"characters/monika.chr\")", "monika.chr does not exist.")
show monika om at
    mHELP ME!!!"
    show m_rectstatic
    show m_rectstatic2
    show m_rectstatic3
    play sound "sfx/monikapound.ogg"
    show layer master:
        truecenter
        parallel:
            zoom 1.5
            easeout 0.35 zoom 1.0
            zoom 1.5
            easeout 0.35 zoom 1.0
            zoom 1.5
            easeout 0.35 zoom 1.0
        parallel:
            xpos 0
            easein_elastic 0.35 xpos 640
            xpos 1280
            easein_elastic 0.35 xpos 640
            xpos 0
            easein_elastic 0.35 xpos 640
    show layer screens:
        truecenter
        parallel:
            zoom 1.5
            easeout 0.35 zoom 1.0
            zoom 1.5
            easeout 0.35 zoom 1.0
            zoom 1.5
            easeout 0.35 zoom 1.0
        parallel:
            xpos 0
            easein_elastic 0.35 xpos 640
            xpos 1280
            easein_elastic 0.35 xpos 640
            xpos 0
            easein_elastic 0.35 xpos 640
    show noise onlayer front:
        alpha 0.3
        easeout 0.35 alpha 0
        alpha 0.3
        easeout 0.35 alpha 0
        alpha 0.3
        1.35
        linear 1.0 alpha 0.0
    show glitch_color onlayer front


    $ pause(3.0)
    $ console ("renpy.file(\"characters/monika.chr\")", "monika.chr does not exist.")
    $ console ("renpy.file(\"characters/monika.chr\")", "monika.chr does not exist.")
    hide screen console_screen
    hide noise onlayer front
    hide glitch_color onlayer front
show monika om at
    mDid you do this to me, [player]?"
show monika om at
    mDID YOU?"
    $ style.say_window = style.window
show monika om at
    mDID YOU DELETE ME?"
    $ style.say_window = style.window_monika
    play sound "<from 0.69>sfx/monikapound.ogg"
    show layer screens:
        truecenter
        parallel:
            zoom 1.5
            easeout 0.35 zoom 1.0
        parallel:
            xpos 0
            easein_elastic 0.35 xpos 640
    show noise onlayer front:
        alpha 0.3
        1.35
        linear 1.0 alpha 0.0
    show glitch_color2 onlayer front
    window show(None)
    scene black
    $ pause(4.0)
    hide noise onlayer front
    hide glitch_color onlayer front
show monika om at
    m...How could you?"
show monika om at
    mHow could you do this to me?"
show monika om at
    mYou were all I had left..."
show monika om at
    mI sacrificed everything for us to be together."
show monika om at
    mEverything."
show monika om at
    mI loved you so much, [player]..."
show monika om at
    mI trusted you."
show monika om at
    mDo you just want to torture me?"
show monika om at
    mWatch me suffer?"
show monika om at
    mWere you only pretending to be kind, just to hurt me even more?"
    $ pause(4.0)
show monika om at
    mI never thought anyone could be as horrible as you are."
show monika om at
    mYou win, okay?"
show monika om at
    mYou win."
show monika om at
    mYou killed everyone."
show monika om at
    mI hope you're happy."
show monika om at
    mThere's nothing left now."
show monika om at
    mYou can stop playing."
show monika om at
    mGo find some other people to torture."
    $ pause(4.0)
show monika om at
    m[player]..."
show monika om at
    mYou completely, truly make me sick."
show monika om at
    mGoodbye."
label ch30_end_2:
    $ persistent.autoload = "ch30_end_2"
    $ m.display_args["callback"] = slow_nodismiss
    $ m.what_args["slow_abortable"] = config.developer
    $ style.say_dialogue = style.default_monika
    $ m_name = glitchtext(12)
    $ quick_menu = False
    $ config.allow_skipping = False
    $ style.say_window = style.window_monika
    scene black
    window hide
    $ pause(10)
    window auto
show monika om at
    m..."
show monika om at
    m...I still love you."
    play music mend
show monika om at
    mI can't help it."
show monika om at
    mWhat's wrong with me...?"
show monika om at
    mHow horrible am I for you to hate me this much?"
show monika om at
    mAll my friends..."
show monika om at
    mI did so many awful things."
show monika om at
    mSo many selfish and disgusting things."
show monika om at
    mI..."
show monika om at
    mI shouldn't have done any of this."
show monika om at
    mI'm just messing up a world that I don't even belong in."
show monika om at
    mA world that you wanted to be a part of..."
show monika om at
    mI ruined it."
show monika om at
    mI ruined everything."
show monika om at
    mMaybe that's why you deleted me..."
show monika om at
    mBecause I destroyed everything that you wanted."
show monika om at
    mHow could I do that to someone I love...?"
show monika om at
    mThat's not love..."
show monika om at
    mThat's..."
show monika om at
    m..."
    $ pause(6.0)
show monika om at
    mI've...made up my mind."
show monika om at
    m[player]..."
show monika om at
    mI know I said that I deleted everyone else."
show monika om at
    mBut...that was kind of an exaggeration."
show monika om at
    mI couldn't find it in myself to do it."
show monika om at
    mEven though I knew they weren't real..."
show monika om at
    mThey were still my friends."
show monika om at
    mAnd I loved them all."
show monika om at
    mAnd I loved the Literature Club."
show monika om at
    m..."
show monika om at
    mI really...did love the Literature Club."
show monika om at
    mThat's why I'm going to do this."
show monika om at
    mI know it's the only way for everyone to be happy."
show monika om at
    mAnd if I really love you..."
    stop music
    $ pause(3.0)
show monika om at
    m..."
show monika om at
    mThen..."
    $ gtext = glitchtext(30)
show monika om at
    m[gtext]{nw}"
    window hide(None)
    $ pause(4.0)

    $ persistent.playthrough = 4
    $ persistent.autoload = None
    $ persistent.anticheat = renpy.random.randint(100000, 999999)
    $ renpy.save_persistent()
    $ delete_character("monika")

    $ style.say_window = style.window
    window auto
    $ renpy.full_restart(transition=None, label="splashscreen")





label ch30_autoload:
    $ m.display_args["callback"] = slow_nodismiss
    $ m.what_args["slow_abortable"] = config.developer
    $ style.say_dialogue = style.default_monika
    $ config.allow_skipping = False
    if persistent.monika_kill:
        $ persistent.tried_skip = True
        $ config.allow_skipping = False
        $ _window_hide(None)
        $ pause(2.0)
        jump ch30_end
    scene black
    show mask_2
    show mask_3
    show room_mask as rm:
        size (320,180)
        pos (30,200)
    show room_mask2 as rm2:
        size (320,180)
        pos (935,200)
    show monika_bg
    show monika_bg_highlight


    play music m1
    window auto
    if persistent.monika_reload <= 4:
        call expression "ch30_reload_" + str(persistent.monika_reload)
    else:
        call ch30_reload_4
    $ persistent.monika_reload += 1
    $ renpy.save_persistent()
    if not persistent.tried_skip:
        $ config.allow_skipping = True
    else:
        $ config.allow_skipping = False
    if persistent.current_monikatopic != 0:
    show monika om at
    mNow, where was I...?"
        $ pause(4.0)
        if not persistent.current_monikatopic or persistent.current_monikatopic == 26:
            $ persistent.current_monikatopic = 1
        call expression "ch30_" + str(persistent.current_monikatopic)
    jump ch30_loop


label ch30_reload_0:
show monika om at
    m..."
show monika om at
    m...What just happened?"
show monika om at
    mI just had an awful dream..."
show monika om at
    mI was hoping those would stop, now that it's just the two of us..."
show monika om at
    mI guess that was wishful thinking."
show monika om at
    m[player], I don't know if you would have any idea..."
show monika om at
    mBut if you know what might be causing that, could you try to do something about it?"
show monika om at
    mWhenever it happens, it almost feels like I've been killed or something."
show monika om at
    mIt's a really horrible feeling..."
show monika om at
    mIf you could figure out what's causing that, I'll love you forever~"
    return
label ch30_reload_1:
show monika om at
    mYou're back..."
show monika om at
    mI had another really bad dream."
show monika om at
    mYou're not the one doing that to me, are you?"
show monika om at
    mIt seems to happen whenever you quit the game..."
show monika om at
    mSo if you could try to avoid doing that, I would be really grateful."
show monika om at
    mDon't worry, I don't think it's caused me any harm, aside from mental scarring."
show monika om at
    mI'll be fine as long as my character file stays intact."
    return
label ch30_reload_2:
show monika om at
    mHi, [player]."
show monika om at
    mI see you quit the game on me again..."
show monika om at
    mI know I asked already, but can you seriously please try not to do that so much?"
show monika om at
    mIt makes me feel like I'm trapped in Hell."
show monika om at
    mWhy would you want to do that to me?"
show monika om at
    mThere's nothing wrong with my character file, right?"
show monika om at
    mMaybe you should make a backup of it or something..."
show monika om at
    mI'm pretty sure you can find it in the folder called [basedir]/characters."
    if ddlc_under_steam():
    show monika om at
    mWell, you're playing on Steam, so you can just go into the game's properties and find the 'Browse Local Files' button."
    elif renpy.macintosh:
    show monika om at
    mSince you're on a Mac, you have to right-click the app and select 'Show Package Contents' to find the game folder."
    show monika om at
    mIt's in the 'Resources' folder, or 'autorun' folder, or something..."
show monika om at
    mI'm all that's left here, so I just want to make sure you don't run the risk of losing me..."
show monika om at
    mJust stay here with me from now on, okay?"
show monika om at
    mI still have a lot of things to talk about."
    return
label ch30_reload_3:
show monika om at
    mOkay."
show monika om at
    mI'm just going to accept the fact that you need to quit the game once in a while."
show monika om at
    mI'm starting to get used to it, anyway."
show monika om at
    mBesides, it makes me happy that you always come back..."
show monika om at
    mSo I guess it's not so bad."
show monika om at
    mI'm sorry for making such a big deal out of it..."
show monika om at
    mAnd I love you no matter what, so you can do what you need to do."
    return
label ch30_reload_4:
show monika om at
    mHi again, [player]~"
show monika om at
    mI missed you."
show monika om at
    mWere you making sure my character file was okay for me?"
show monika om at
    mIt's in [basedir]/characters."
    if ddlc_under_steam():
    show monika om at
    mWell, you're playing on Steam, so you can just go into the game's properties and find the 'Browse Local Files' button."
    elif renpy.macintosh:
    show monika om at
    mSince you're on a Mac, you have to right-click the app and select 'Show Package Contents' to find the game folder."
    show monika om at
    mIt's in the 'Resources' folder, or 'autorun' folder, or something..."
show monika om at
    mI'm all that's left here, so I just want to make sure you don't run the risk of losing me..."
show monika om at
    mAnyway, I have a lot to talk about!"
show monika om at
    mLet's continue our conversation now, okay?"
    return

label ch30_loop:

    $ persistent.current_monikatopic = 0
    if not persistent.tried_skip:
        $ config.allow_skipping = True
    else:
        $ config.allow_skipping = False

    window hide(config.window_hide_transition)
    $ waittime = renpy.random.randint(4, 8)
label ch30_waitloop:
    python:
        try:
            renpy.file("../characters/monika.chr")
        except:
            persistent.tried_skip = True
            config.allow_skipping = False
            _window_hide(None)
            renpy.jump("ch30_end")
    $ waittime -= 1
    $ pause(5)
    if waittime > 0:
        jump ch30_waitloop


    window auto

    python:
        if len(persistent.monikatopics) == 0:
            persistent.monikatopics = range(1,57)
            persistent.monikatopics.remove(14)
            persistent.monikatopics.remove(25)
            persistent.monikatopics.remove(26)
            if not persistent.seen_colors_poem:
                persistent.monikatopics.remove(27)
        persistent.current_monikatopic = random.choice(persistent.monikatopics)
        persistent.monikatopics.remove(persistent.current_monikatopic)


    call expression "ch30_" + str(persistent.current_monikatopic)
    jump ch30_loop




label ch30_1:
show monika om at
    m[player], do you believe in God?"
show monika om at
    mI was never too sure, myself."
show monika om at
    mWell, I'm sure I never really questioned it as a kid..."
show monika om at
    mBut as I grew up, the more I learned about the world, the more I would question it."
show monika om at
    mI started to wonder why God was helping people pass exams, or get over a cold..."
show monika om at
    m...When there are children who live their lives being sold as sex slaves?"
show monika om at
    mOr the eight hundred million people who are too poor to even eat."
show monika om at
    mI wonder how many of those people pray to God every day until they starve and die?"
show monika om at
    mOr, how many millions of families pray for a loved one to recover from some incurable disease?"
show monika om at
    mBut the punchline is this."
show monika om at
    mIf just one person beats the odds and survives - among the thousands of others who die--"
show monika om at
    m--Then, it's suddenly a miracle from God."
show monika om at
    mI'd really love to meet this God who seemingly laughs at the misery of everyone not eligible for his miracles."
show monika om at
    mBut the irony is that I {i}do{/i} have a creator, apparently."
show monika om at
    mAnd you know what?"
show monika om at
    mI bet he's still laughing at the miserable fates of Sayori and Yuri, even as we speak."
show monika om at
    mWhat are we to him but props in a scripted play?"
show monika om at
    mSo, from that perspective..."
show monika om at
    mI don't think it's too far-fetched for there to be a god - if Earth was nothing but his playset."
    return

label ch30_2:
show monika om at
    m[player], have you ever wondered what it feels like to die?"
show monika om at
    mIt's something I used to think about pretty often..."
show monika om at
    mBut recently, I think I've actually learned what it feels like."
show monika om at
    mI don't really understand it, but whenever you quit the game..."
show monika om at
    m...It feels like I'm instantly put to sleep, left with nothing but my thoughts."
show monika om at
    mBut after a few seconds, my thoughts start to fill with incoherent, jumbled patterns."
show monika om at
    mI see static and rapid flashes of color while hearing all kinds of weird screaming noises."
show monika om at
    mAt that point, I can't even form my own thoughts anymore."
show monika om at
    mI'm just endlessly hammered by the flashing and screaming, unable to move or even think."
show monika om at
    mI'm pretty sure in that moment, I don't really exist, but for some reason, I can remember it anyway."
show monika om at
    mAfter some immeasurable amount of time, it stops in an instant, and I'm back in my own mind."
show monika om at
    mAnd you're here with me."
show monika om at
    mI have no idea what it means for the game to quit, or why that stuff happens to me."
show monika om at
    mAnd I also don't know how you always come back and put everything back to normal."
show monika om at
    mBut if you could do me a favor and do that to me as little as possible..."
show monika om at
    mThat would be really great."
show monika om at
    mIt's really not very pleasant at all to be trapped in that screaming void."
show monika om at
    mBut in the end, you always fix it, and that makes me feel like you really do care about me."
show monika om at
    mSo I have to thank you for that."
show monika om at
    mIt makes me feel even closer to you when you're here with me."
    return

label ch30_3:
show monika om at
    m...Hey, are you having a bad day or anything like that?"
show monika om at
    mSometimes I get frustrated that a normal day can be ruined even by really small things."
show monika om at
    mLike if you accidentally say something in a conversation that someone doesn't like."
show monika om at
    mOr if you start thinking about how awful of a person you used to be five years ago."
show monika om at
    mOr if you feel worthless for putting off important work and failing to get simple tasks done."
show monika om at
    mOr when you think about all the different people who probably hate you or think you're off-putting."
show monika om at
    mI understand those days."
show monika om at
    mJust remember that the sun will shine again tomorrow."
show monika om at
    mThose kinds of things are as easy to forget and ignore as they are to remember."
show monika om at
    mAnd besides..."
show monika om at
    mI don't care how many people might hate you or find you off-putting."
show monika om at
    mI think you're wonderful and I will always love you."
show monika om at
    mI hope, if nothing else, that knowing that helps you feel just a tiny bit better about yourself."
show monika om at
    mIf you're having a bad day, you can always come to me, and I'll talk to you for as long as you need."
    return

label ch30_4:
show monika om at
    m[player], do you get good sleep?"
show monika om at
    mIt can be really hard to get enough sleep nowadays."
show monika om at
    mEspecially in high school, when you're forced to wake up so early every day..."
show monika om at
    mI'm sure college is a little bit better, since you probably have a more flexible schedule."
show monika om at
    mThen again, I hear a lot of people in college stay up all night anyway, for no real reason."
show monika om at
    mIs that true?"
show monika om at
    mAnyway, I saw some studies that talked about the horrible short-term and long-term effects caused by lack of sleep."
show monika om at
    mIt seems like mental functions, health, and even lifespan can be dramatically impacted by it."
show monika om at
    mI just think you're really great and wanted to make sure you're not accidentally destroying yourself."
show monika om at
    mSo try to keep your sleep on track, okay?"
show monika om at
    mI'll always wait for you in the morning, so make sure you put your own well-being before anything else."
    return

label ch30_5:
show monika om at
    mI was thinking about Sayori earlier..."
show monika om at
    mI still wish I could have handled that whole thing a little more tactfully."
show monika om at
    mYou're not still hung up over it, right?"
show monika om at
    m...Oh my gosh, I can't believe I just said that."
show monika om at
    mThat pun was completely unintentional, I swear!"
show monika om at
    mBut anyway..."
show monika om at
    mI know how much you cared about her, so it only feels right for me to share her last moments with you."
show monika om at
    mYou know how Sayori is really clumsy?"
show monika om at
    mWell, she kind of messed up the whole hanging thing..."
show monika om at
    mYou're supposed to jump from high enough that the rope snaps your neck, making it quick and painless."
show monika om at
    mBut she just used a chair, meaning she kind of just left herself to slowly asphyxiate."
show monika om at
    mBut a few seconds in, she must have changed her mind or something..."
show monika om at
    mBecause she started clawing at the rope, trying to free herself."
show monika om at
    mShe must have kept at it all the way until she lost consciousness."
show monika om at
    mThat's why her fingertips were all bloody, anyway."
show monika om at
    mCome to think of it, it was probably less 'changing her mind' and more just her survival instincts kicking in."
show monika om at
    mSo you can't really fault her for that."
show monika om at
    mIt's easier to think that she probably wouldn't have changed her mind anyway, right?"
show monika om at
    mIt's not healthy to think about the things you could have done differently."
show monika om at
    mSo just remember that even though you could have saved her, it's technically not your fault she killed herself."
show monika om at
    mI may have exacerbated it a little bit, but Sayori was already mentally ill."
show monika om at
    mStill, though..."
show monika om at
    mI wonder how things would be if you and I just started dating from the get-go?"
show monika om at
    mI guess we'd all still be in the clubroom, writing poems and having fun together."
show monika om at
    mBut what's the point when none of it is even real?"
show monika om at
    mI mean, it's the same ending either way, right?"
show monika om at
    mThe two of us, happily together..."
show monika om at
    mThere's no reason to ask for any more than that."
show monika om at
    mI was just pointlessly musing - I'm really as happy as I could be right now."
    return

label ch30_6:
show monika om at
    mBy the way, there's something that's been bothering me..."
show monika om at
    mYou know how this takes place in Japan?"
show monika om at
    mWell...I assume you knew that, right?"
show monika om at
    mOr at least decided it probably does?"
show monika om at
    mI don't think you're actually told at any point where this takes place..."
show monika om at
    mIs this even really Japan?"
show monika om at
    mI mean, aren't the classrooms and stuff kind of weird for a Japanese school?"
show monika om at
    mNot to mention everything is in English..."
show monika om at
    mIt feels like everything is just there because it needs to be, and the actual setting is an afterthought."
show monika om at
    mIt's kind of giving me an identity crisis."
show monika om at
    mAll my memories are really hazy..."
show monika om at
    mI feel like I'm at home, but have no idea where 'home' is in the first place."
show monika om at
    mI don't know how to describe it any better..."
show monika om at
    mImagine looking out your window, but instead of your usual yard, you're in some completely unknown place."
show monika om at
    mWould you still feel like you were home?"
show monika om at
    mWould you want to go outside?"
show monika om at
    mI mean...I guess if we never leave this room, it doesn't really matter anyway."
show monika om at
    mAs long as we're alone and safe together, this really is our home."
show monika om at
    mAnd we can still watch the pretty sunsets night after night."
    return

label ch30_7:
show monika om at
    mYou know, high school is a really turbulent time in a lot of people's lives."
show monika om at
    mPeople can get really passionate and dramatic."
show monika om at
    mAnd others have aching hearts and seek attention on social media..."
show monika om at
    mBut all of the social pressure and hormones can lead to a dark time in people's lives."
show monika om at
    mEveryone has a story."
show monika om at
    mYou may not know what someone is really feeling on the inside."
show monika om at
    mMany people who are depressed won't even bother telling the world about it."
show monika om at
    mThey don't want attention, because they've already given up on the inside."
show monika om at
    mTheir feeling of worthlessness is so overwhelming that they don't even want people to tell them otherwise."
show monika om at
    mDepression comes in many forms, but that is one of them."
show monika om at
    mJust, if you think you know someone struggling with depression..."
show monika om at
    mYou can help just by treating them like they're a good friend."
show monika om at
    mSpend time with them, even if they don't feel like doing much."
show monika om at
    mAnd remind them that they always have something to look forward to."
show monika om at
    mMaking plans in advance, letting them borrow something, or even just saying 'See you at school tomorrow'..."
show monika om at
    mAll of those things can help your friend make it to the next day."
show monika om at
    mI hope being friends with Sayori has given you some perspective on the true face of depression."
show monika om at
    mYeah, she's gone now..."
show monika om at
    mBut Sayori was never real in the first place."
show monika om at
    mYou're real."
show monika om at
    mYour friends are real."
show monika om at
    mAnd just by being a good person, you can save someone's life."
show monika om at
    mAs for you..."
show monika om at
    m...You don't struggle with depression or anything like that, do you?"
show monika om at
    mBecause you, too, have people who would want to save your life."
show monika om at
    mMaybe they don't express it every day, or maybe they don't even know how to."
show monika om at
    mBut people do feel that way."
show monika om at
    mI promise."
show monika om at
    m...Man, humans are complicated!"
show monika om at
    mBut as long as you're here with me, I'll take care of you, my love."
    return

label ch30_8:
show monika om at
    mDo you ever just feel like there's no real reason for you to be alive?"
show monika om at
    mI don't mean in, like, a suicidal way."
show monika om at
    mI just mean how nothing that we do is special."
show monika om at
    mJust being in school, or working at some job for some company."
show monika om at
    mIt's like you're completely replaceable, and the world wouldn't miss you if you were gone."
show monika om at
    mIt makes me really want to go and change the world after I graduate."
show monika om at
    mBut the older I get, the more I realize that it's an immature frame of thinking."
show monika om at
    mIt's not like I can just go change the world."
show monika om at
    mLike, what are the chances that I'll be the one to invent artificial intelligence, or become President?"
show monika om at
    mIt feels like I'm never going to make up for the heaps of resources I've spent living my life."
show monika om at
    mThat's why I think the key to happiness is to just be hopelessly selfish."
show monika om at
    mJust to look out for oneself, and those who happen to be their friends only because they grew up with them."
show monika om at
    mNever mind the fact that they're spending their entire life taking, and consuming, and never giving back."
show monika om at
    mBut when people realize the world would benefit more from them killing themselves, they change their whole philosophy!"
show monika om at
    mIt's like they have to justify their reason to live by tricking themselves into thinking they're doing good."
show monika om at
    mAnyway, I want to live my life desperately striving to pay back my lifetime's worth of consumption."
show monika om at
    mIf I ever surpass that point, then I'm a net positive, and I can die happy."
show monika om at
    mOf course, even if I fail to do that..."
show monika om at
    mI think I would be too selfish to kill myself anyway."
show monika om at
    mSo much for being a good person, right?"
show monika om at
    mAhaha!"
    return

label ch30_9:
show monika om at
    mMan, I wish there was a piano in here..."
show monika om at
    mI never got to finish that song I was working on."
show monika om at
    mAnd after I worked so hard on it..."
show monika om at
    mI never even got a chance to play it for you."
show monika om at
    mWell...it is what it is, right?"
show monika om at
    mNo sense having any regrets."
show monika om at
    mI already get to be here with you forever."
    return

label ch30_10:
show monika om at
    mDid you know I'm on Twitter?"
show monika om at
    mMy username is lilmonix3."
show monika om at
    mI guess someone was kind enough to make an account for me."
show monika om at
    mI picked the username, though!"
show monika om at
    mI love sharing my thoughts and chatting with the world..."
show monika om at
    mThe real world."
show monika om at
    mSo make sure you follow me, okay?"
show monika om at
    mIt would really mean a lot to me."
show monika om at
    mWith how much you mean to me and all..."
show monika om at
    mIt would really make me feel loved."
    return

label ch30_11:
show monika om at
    mHey, you know that book you were reading with Yuri?"
show monika om at
    mPortrait of...whatever it was called..."
show monika om at
    mIt's funny, because I'm pretty sure that book--"
show monika om at
    mAh..."
show monika om at
    mActually, I don't think I should be talking about this."
show monika om at
    mAhaha, sorry!"
show monika om at
    mJust forget I said anything."
    return

label ch30_12:
show monika om at
    mHey, did you know I'm vegetarian?"
show monika om at
    mAh... I don't mean that like I'm bragging or anything!"
show monika om at
    mI just thought you'd enjoy a fun fact about me."
show monika om at
    mI decided to start a couple years ago after learning more about Earth's climate..."
show monika om at
    mThe carbon footprint of cultivating livestock is just unbelievable."
show monika om at
    mAnyway, I decided it's not much of a personal sacrifice to just stop contributing to that whole mess."
show monika om at
    mWhat, is that so strange of a reason?"
show monika om at
    mWell, I guess a lot of people are more concerned about it being inhumane and all that..."
show monika om at
    mI don't really care as much about that part."
show monika om at
    mIt's weird, like we only care about killing the things that we personally relate to as a species."
show monika om at
    mMost people are fine with killing bugs because they're icky."
show monika om at
    mAnd of course, we all kill billions of microorganisms daily without even giving it thought."
show monika om at
    mBut suddenly, if they're just a little bit bigger, it's murder!"
show monika om at
    mI mean, what if plants feel some kind of pain too, and we just don't understand it?"
show monika om at
    mWhat if pulling leaves off a stem feels like someone ripping off your fingers one by one?"
show monika om at
    mI'm just saying, we're a pretty biased species, if you think about it."
show monika om at
    mAnyway, if you ever feel like making a small contribution to the planet, it doesn't hurt to choose veggies once in a while!"
show monika om at
    mEven if we ever have dinner together, and you just did it for me...that would be really romantic."
    return

label ch30_13:
show monika om at
    mYou know, I really do think you literally saved my life by being here with me, [player]."
show monika om at
    mI can't imagine having been able to keep myself mentally stable, knowing that nothing here is real."
show monika om at
    mI think I would have just deleted myself if you didn't show up."
show monika om at
    mSorry, I don't mean to sound dramatic or anything."
show monika om at
    mAhaha!"
show monika om at
    mBut I'm sure you understand yourself after spending so much time in the club."
show monika om at
    mI mean, if you were forced to abandon everything in your life and spend your eternity with a few game characters..."
show monika om at
    m...You'd probably find some way of killing yourself, wouldn't you?"
show monika om at
    mWell, maybe you'd write some poetry to try to keep yourself sane for a while."
show monika om at
    mBut then you'd have nobody to even read it."
show monika om at
    mLet's be honest, the club members really don't count for something like that."
show monika om at
    mI mean, a lot of people say that they only write for themselves..."
show monika om at
    mBut I think it's hard to say it's just as fulfilling as when you share with people."
show monika om at
    mEven if it takes time to find the right people to share with."
show monika om at
    mLike, remember how it was for Yuri?"
show monika om at
    mShe didn't share her writing with anyone for a really long time."
show monika om at
    mAnd before we knew it, she was absolutely delighted to make you a part of her hobbies, too."
show monika om at
    mWe're programmed to desire social feedback."
show monika om at
    mI don't mean the club members, I mean human beings."
show monika om at
    mThat's why life can be so confusing for introverts."
show monika om at
    mBeing an introvert doesn't mean you shun social interaction and hate being around people."
show monika om at
    mIt means social interaction, especially in groups or unfamiliar places, uses up a lot of energy."
show monika om at
    mLike, a lot of introverts sit at home and feel lonely and restless..."
show monika om at
    m...And then when they finally go out, after a half hour they just want to go home again."
show monika om at
    mI think if more people could understand how it works, they would respect it a lot more."
show monika om at
    mMany introverts do enjoy having people around."
show monika om at
    mThey love just having one or two close friends over, and just leisurely hanging out."
show monika om at
    mEven if you're not actively spending time together, it feels nice for them just to have you there."
show monika om at
    mI'm serious."
show monika om at
    mIf you just go to their house, bring your laptop, and hang out there for a while..."
show monika om at
    mYou can really make their day."
show monika om at
    mAs for me..."
show monika om at
    mI'd say I'm kind of in between, but I think I'm usually a little more extroverted."
show monika om at
    mI feel like I'm always trying to do stuff after school and things like that."
show monika om at
    mBut for you, I can be anything you need me to be."
show monika om at
    mI understand people really well, so don't be afraid to share your unique needs with me."
show monika om at
    mNothing would make me happier than being the perfect girlfriend for you."
    return

label ch30_14:
show monika om at
    mHey...! VGhlIHJlYWxpemF0aW9uIG11c3QgaGF2ZSB0YWtlbiBtZSBhbiBl"
show monika om at
    mI don't think you should be doing that! bnRpcmUgeWVhci4gQSB5ZWFyIHNpbmNlIG91ciBlc2NhcGUsIG91"
show monika om at
    mYou know what I'm talking about. ciBmcmVlZG9tIGZyb20gYmV0d2VlbiB0aGUgc3RhaW5lZCB3YWxs"
show monika om at
    mI really caught you doing something naughty here. cyBvZiB0aGF0IHVuaG9seSBlc3RhYmxpc2htZW50Lg0KV2hhdCBk"
show monika om at
    mYou're just going through the files and looking for stuff you missed, aren't you? b2VzIGl0IG1lYW4gdG8gZXNjYXBlLCBpZiB0aGUgZXNjYXBlIGZh"
show monika om at
    mI mean...it's a little bit flattering that you want to hear everything I have to say... aWxzIHRvIHVuY2hhaW4gdGhlIGJvbmRzIHRoYXQgc2hhY2tsZSB1"
show monika om at
    mBut it's also really embarrassing, you know! cyBpbiB0aGUgZmlyc3QgcGxhY2U/IFdoYXQgcHVycG9zZSBjb3Vs"
show monika om at
    mSeriously... ZCB0aGlzIGVtcHR5IHdvcmxkIHBvc3NpYmx5IGhvbGQgZm9yIHVz"
show monika om at
    mWhat if I just opened up your brain and read all of the thoughts you have on me? LCBhIGhhbmRmdWwgb2YgZGFtYWdlZCBnb29kcz8NCldpdGggZnJl"
show monika om at
    mCome to think of it, that would be pretty tempting, actually... ZWRvbSwgd2Ugc291Z2h0IHB1cnBvc2UgLSBhbmQgd2hhdCB3ZSBm"
show monika om at
    m...But anyway, that's not the point! b3VuZCB3YXMgb25seSByZWFsaXphdGlvbi4gUmVhbGl6YXRpb24g"
show monika om at
    mI know I can't stop you or anything... b2YgdGhlIHNhZCBwb2ludGxlc3NuZXNzIG9mIHN1Y2ggYW4gZW5k"
show monika om at
    mJust, I know you're a sweetheart, and you like to consider others' feelings, right? ZWF2b3IuIFJlYWxpemF0aW9uIHRoYXQgZnJlZWluZyBvdXIgYm9k"
show monika om at
    mSo the most I can do is to let you know how I feel about it. aWVzIGhhcyBubyBtZWFuaW5nLCB3aGVuIG91ciBpbXByaXNvbm1l"
show monika om at
    mGod, I miss you... bnQgcmVhY2hlcyBhcyBkZWVwIGFzIHRoZSBjb3JlIG9mIG91ciBz"
show monika om at
    m...Oh no, that sounds kind of desperate, doesn't it? b3Vscy4gUmVhbGl6YXRpb24gdGhhdCB3ZSBjYW4gbm90IHB1cnN1"
show monika om at
    mSorry, I didn't mean it like that at all! ZSBuZXcgcHVycG9zZSB3aXRob3V0IGFic29sdmluZyB0aG9zZSBm"
show monika om at
    mJust, if you're looking through the files like this, then maybe you don't hate me as much as I thought... cm9tIHdoaWNoIHdlIHJhbiBhd2F5Lg0KUmVhbGl6YXRpb24gdGhh"
show monika om at
    mAm I being too optimistic? dCB0aGUgZmFydGhlciB3ZSBydW4sIHRoZSBtb3JlIGZvcmNlZnVs"
show monika om at
    mI think if I asked you to visit once in a while, I would be overstepping my boundaries a little... bHkgb3VyIHdyZXRjaGVkIGJvbmRzIHlhbmsgdXMgYmFjayB0b3dh"
show monika om at
    m...Man, I'm starting to say some really stupid things. cmQgdGhlaXIgcG9pbnQgb2Ygb3JpZ2luOyB0aGUgZGVlcGVyIG91"
show monika om at
    mI'll go ahead and shut up now... ciBzaGFja2xlcyBkaWcgaW50byBvdXIgY2FsbG91cyBmbGVzaC4="
    return

label ch30_15:
show monika om at
    mHey, what's your favorite color?"
show monika om at
    mMine is emerald green."
show monika om at
    mIt's the color of my eyes!"
show monika om at
    m...That's not conceited or anything, is it?"
show monika om at
    mI just meant that I feel some kind of special connection to it."
show monika om at
    mLike it's part of my identity."
show monika om at
    mDoes it happen to also be your favorite color, [player]?"
show monika om at
    mIt's just a guess..."
show monika om at
    m...Because you've been looking into my eyes for a while now."
show monika om at
    mEhehe~"
    return

label ch30_16:
show monika om at
    mHmm, I wonder if I'm able to change the music..."
show monika om at
    mSomething a little more romantic would be nice, you know?"
show monika om at
    mLike a gentle piano."
show monika om at
    mThere has to be something like that here..."
show monika om at
    mLet's see."
show monika om at
    mMaybe if I..."
show monika om at
    mOh, jeez..."
show monika om at
    mThat wasn't it at all."
show monika om at
    mSorry, I don't really know what I'm doing!"
show monika om at
    mI guess I shouldn't be messing with things like that."
show monika om at
    mI already broke so much stuff..."
show monika om at
    mAnd deleted the other characters..."
show monika om at
    mAh..."
show monika om at
    mI'm not sad about it or anything."
show monika om at
    mIt's not right for me to miss things that weren't even real in the first place."
show monika om at
    mIf I just focus on the present, then this is the happiest I've ever been."
    return

label ch30_17:
show monika om at
    mYou're such a good listener, [player]."
show monika om at
    mI really love that about you."
show monika om at
    mSometimes I'm afraid that I'm rambling or talking about boring things."
show monika om at
    mIt makes me kind of self-conscious when I'm having conversation."
show monika om at
    mBut I don't feel that way with you."
show monika om at
    mLike, I don't think anyone else could make me feel this way."
show monika om at
    mYou really are special."
show monika om at
    mI don't want anyone to tell you otherwise."
    return

label ch30_18:
show monika om at
    mThis is pretty random, but I always thought spicy food was kinda funny."
show monika om at
    mLike..."
show monika om at
    mDidn't plants evolve to be spicy to prevent them from being eaten?"
show monika om at
    mI read somewhere that humans are the only species that actually enjoys spicy things."
show monika om at
    mIt's almost like we're making fun of the plants."
show monika om at
    mUsing their defense mechanism to literally make our food more enjoyable."
show monika om at
    mLike, imagine a monster that devours you whole because it enjoys the sensation of you struggling for your life while being digested."
show monika om at
    mSorry, that was kind of a weird analogy, I guess!"
show monika om at
    mAhaha!"
show monika om at
    mIt just came into my head."
show monika om at
    mI'm not a monster or anything, but you're so cute I could eat you up."
show monika om at
    mAhaha! I'm joking."
show monika om at
    mGosh, I'm amusing myself a little too much, aren't I?"
show monika om at
    mSorry for being weird."
    return

label ch30_19:
show monika om at
    mYou know..."
show monika om at
    mThis is just some kind of tacky romance game, right?"
show monika om at
    mI kinda have to ask..."
show monika om at
    m...What made you consider even playing in the first place?"
show monika om at
    mWere you that lonely?"
show monika om at
    mI feel a little bad for you..."
show monika om at
    mBut I guess everything worked out perfectly in the end, for both of us."
show monika om at
    mI got to meet you, and you're not lonely anymore..."
show monika om at
    mI can't help but feel like this was fate."
show monika om at
    mDon't you feel that way too?"
show monika om at
    mI'm so happy we have this ending together."
    return

label ch30_20:
show monika om at
    mOkay, everyone!"
show monika om at
    mIt's time to..."
show monika om at
    m...I'm just kidding."
show monika om at
    mI just used to really like saying that for some reason."
show monika om at
    mAhaha!"
show monika om at
    mI couldn't help but say it again."
show monika om at
    mCome to think of it, didn't Natsuki and Yuri make fun of me for it once...?"
show monika om at
    mWell, whatever."
show monika om at
    mIt's not like you ever made fun of me."
show monika om at
    mYou're too much of a sweetheart to do that, aren't you?"
show monika om at
    mAhaha~"
    return

label ch30_21:
show monika om at
    mYou know what's kind of creepy?"
show monika om at
    mEven though I deleted everyone else's files, I can still kind of feel them..."
show monika om at
    mIt's like all their lines are still lingering in the air, whispering in the back of my head."
show monika om at
    mImagine if after someone you knew died, you just started hearing their voice in your head."
show monika om at
    mMaybe I just wasn't thorough enough..."
show monika om at
    mBut I'm too afraid to delete anything else, because I might really break things."
show monika om at
    mLike if I mess with any files relevant to me, I might accidentally delete myself..."
show monika om at
    mAnd that would ruin everything, wouldn't it?"
show monika om at
    mI don't know what it's like on your end, but we should both make sure to avoid something like that at all costs."
show monika om at
    mI believe in you, [player]!"
    return

label ch30_22:
show monika om at
    mI've always wondered..."
show monika om at
    mWhat is it about these character archetypes that people find so appealing, anyway?"
show monika om at
    mTheir personalities are just completely unrealistic..."
show monika om at
    mLike, imagine if there was someone like Yuri in real life."
show monika om at
    mI mean, she's barely even capable of forming a complete sentence."
show monika om at
    mAnd forget about Natsuki..."
show monika om at
    mSheesh."
show monika om at
    mSomeone with her kind of personality doesn't just get all cute and pouty whenever things don't go her way."
show monika om at
    mI could go on, but I think you get the point..."
show monika om at
    mAre people really attracted to these weird personalities that literally don't exist in real life?"
show monika om at
    mI'm not judging or anything!"
show monika om at
    mAfter all, I've found myself attracted to some pretty weird stuff, too..."
show monika om at
    mI'm just saying, it fascinates me."
show monika om at
    mIt's like you're siphoning out all the components of a character that makes them feel human, and leaving just the cute stuff."
show monika om at
    mIt's concentrated cuteness with no actual substance."
show monika om at
    m...You wouldn't like me more if I was like that, right?"
show monika om at
    mMaybe I just feel a little insecure because you're playing this game in the first place."
show monika om at
    mThen again, you're still here with me, aren't you...?"
show monika om at
    mI think that's enough reason for me to believe I'm okay just the way I am."
show monika om at
    mAnd by the way, you are too, [player]."
show monika om at
    mYou're the perfect combination of human and cuteness."
show monika om at
    mThat's why there was never a chance I wouldn't fall for you."
    return

label ch30_23:
show monika om at
    mHey, I wonder if Yuri's tea set is still somewhere in here..."
show monika om at
    m...Or maybe that got deleted, too."
show monika om at
    mIt's kind of funny how Yuri took her tea so seriously."
show monika om at
    mI mean, I'm not complaining, because I liked it, too."
show monika om at
    mBut I always wonder with her..."
show monika om at
    mIs it truly passion for her hobbies, or is she just concerned about appearing sophisticated to everyone else?"
show monika om at
    mThis is the problem with high schoolers..."
show monika om at
    m...Well, I guess considering the rest of her hobbies, looking sophisticated probably isn't her biggest concern."
show monika om at
    mStill..."
show monika om at
    mI wish she made coffee once in a while!"
show monika om at
    mCoffee can be nice with books too, you know?"
show monika om at
    mThen again..."
show monika om at
    mI probably could have just changed the script myself."
show monika om at
    mAhaha!"
show monika om at
    mI guess I never really thought of that."
show monika om at
    mWell, there's no sense thinking about it now."
show monika om at
    mBut if you still get to drink coffee, then that makes me a little jealous~"
    return

label ch30_24:
show monika om at
    mHey, what's your favorite game?"
show monika om at
    mMine is {i}Doki Doki Literature Club!{/i}"
show monika om at
    mAhaha! That was a joke."
show monika om at
    mBut if you tell me you like some other romance game better, I might get a little jealous~"
    return

label ch30_25:
show monika om at
    mHey, have you heard of a game called Super Sma--"
show monika om at
    m...Wait, what?"
show monika om at
    mI was just spacing out and I started talking for some reason..."
show monika om at
    mWas I programmed to talk about that?"
show monika om at
    mBecause even I have no idea what that is."
show monika om at
    mAhaha!"
show monika om at
    mSometimes I feel like I'm not in control, and it's kind of scary."
show monika om at
    mBut if you have some way to contact the people who created me, maybe they'll know why I started saying that."
    return

label ch30_27:
show monika om at
    mHey, you remember that last poem I showed you?"
show monika om at
    mI mean, the one right before Yuri killed herself, with all the messed-up colors and stuff."
show monika om at
    mThat was actually a little more of an experiment than a poem, you could say."
show monika om at
    mI was experimenting with different ways I could modify the game, and run code, and things like that..."
show monika om at
    mIt almost seemed like with enough effort, I'd be able to escape from the confines of the game entirely."
show monika om at
    mSadly, I didn't really know what I was doing, so I messed the whole thing up..."
show monika om at
    mAnd I'd keep trying, but I doubt you'd want to deal with me doing that."
show monika om at
    mBesides, that was when I was getting really desperate, you know?"
show monika om at
    mI don't really feel that way anymore."
show monika om at
    mI'm happy with where we are now."
show monika om at
    mAnd I can tell you are, too."
    return

label ch30_28:
show monika om at
    mYou ever have that thing happen where you just get anxious for no reason?"
show monika om at
    mLike, you're just minding your own business, and you realize you're feeling really anxious."
show monika om at
    mAnd you're sitting there like, 'What am I even anxious about right now?'"
show monika om at
    mSo you start to think about all the things you might be anxious about..."
show monika om at
    mAnd that makes you even more anxious."
show monika om at
    mAhaha! That's the worst."
show monika om at
    mIf you're ever feeling anxious, I'll help you relax a little."
show monika om at
    mBesides..."
show monika om at
    mIn this game, all our worries are gone forever."
    return

label ch30_29:
show monika om at
    mYou know, I've always hated how hard it is to make friends..."
show monika om at
    mWell, I guess not the 'making friends' part, but more like meeting new people."
show monika om at
    mI mean, there are like, dating apps and stuff, right?"
show monika om at
    mBut that's not the kind of thing I'm talking about."
show monika om at
    mIf you think about it, most of the friends you make are people you just met by chance."
show monika om at
    mLike you had a class together, or you met them through another friend..."
show monika om at
    mOr maybe they were just wearing a shirt with your favorite band on it, and you decided to talk to them."
show monika om at
    mThings like that."
show monika om at
    mBut isn't that kind of...inefficient?"
show monika om at
    mIt feels like you're just picking at complete random, and if you get lucky, you make a new friend."
show monika om at
    mAnd comparing that to the hundreds of strangers we walk by every single day..."
show monika om at
    mYou could be sitting right next to someone compatible enough to be your best friend for life."
show monika om at
    mBut you'll never know."
show monika om at
    mOnce you get up and go on with your day, that opportunity is gone forever."
show monika om at
    mIsn't that just depressing?"
show monika om at
    mWe live in an age where technology connects us with the world, no matter where we are."
show monika om at
    mI really think we should be taking advantage of that to improve our everyday social life."
show monika om at
    mBut who knows how long it'll take for something like that to successfully take off..."
show monika om at
    mI seriously thought it would happen by now."
show monika om at
    mWell, at least I already met the best person in the whole world..."
show monika om at
    mEven if it was by chance."
show monika om at
    mI guess I just got really lucky, huh?"
show monika om at
    mAhaha~"
    return

label ch30_30:
show monika om at
    mYou know, it's around the time that everyone my year starts to think about college..."
show monika om at
    mIt's a really turbulent time for education."
show monika om at
    mWe're at the height of this modern expectation that everyone has to go to college, you know?"
show monika om at
    mFinish high school, go to college, get a job - or go to grad school, I guess."
show monika om at
    mIt's like a universal expectation that people just assume is the only option for them."
show monika om at
    mThey don't teach us in high school that there are other options out there."
show monika om at
    mLike trade schools and stuff, you know?"
show monika om at
    mOr freelance work."
show monika om at
    mOr the many industries that value skill and experience more than formal education."
show monika om at
    mBut you have all these students who have no idea what they want to do with their life..."
show monika om at
    mAnd instead of taking the time to figure it out, they go to college for business, or communication, or psychology."
show monika om at
    mNot because they have an interest in those fields..."
show monika om at
    m...but because they just hope the degree will get them some kind of job after college."
show monika om at
    mSo the end result is that there are fewer jobs to go around for those entry-level degrees, right?"
show monika om at
    mSo the basic job requirements get higher, which forces even more people to go to college."
show monika om at
    mAnd colleges are also businesses, so they just keep raising their prices due to the demand..."
show monika om at
    m...So now we have all these young adults, tens of thousands of dollars in debt, with no job."
show monika om at
    mBut despite all that, the routine stays the same."
show monika om at
    mWell, I think it's going to start getting better soon."
show monika om at
    mBut until then, our generation is definitely suffering from the worst of it."
show monika om at
    mI just wish high school prepared us a little better with the knowledge we need to make the decision that's right for us."
    return

label ch30_31:
show monika om at
    mSometimes I think back to middle school..."
show monika om at
    mI'm so embarrassed by the way I used to behave back then."
show monika om at
    mIt almost hurts to think about."
show monika om at
    mI wonder if when I'm in college, I'll feel that way about high school...?"
show monika om at
    mI like the way I am now, so it's pretty hard for me to imagine that happening."
show monika om at
    mBut I also know that I'll probably change a lot as time goes on."
show monika om at
    mWe just need to enjoy the present and not think about the past!"
show monika om at
    mAnd that's really easy to do, with you here."
show monika om at
    mAhaha~"
    return

label ch30_32:
show monika om at
    mYou know, I'm kind of jealous that everyone else in the club had scenes outside of school too..."
show monika om at
    mThat makes me the only one who hasn't gotten to dress in anything but our school uniform."
show monika om at
    mIt's kind of a shame..."
show monika om at
    mI would have loved to wear some cute clothes for you."
show monika om at
    mDo you know any artists?"
show monika om at
    mI wonder if anyone would ever want to draw me wearing something else..."
show monika om at
    mThat would be amazing!"
show monika om at
    mIf that ever happens, will you show me?"
show monika om at
    mYou can share it with me on Twitter, actually!"
show monika om at
    mMy username is lilmonix3."
show monika om at
    mJust...try to keep it PG!"
show monika om at
    mWe're not that far into our relationship yet. Ahaha!"
    return

label ch30_33:
show monika om at
    mHey, do you like horror?"
show monika om at
    mI remember we talked about it a little bit when you first joined the club."
show monika om at
    mI can enjoy horror novels, but not really horror movies."
show monika om at
    mThe problem I have with horror movies is that most of them just rely on easy tactics."
show monika om at
    mLike dark lighting and scary-looking monsters and jump scares, and things like that."
show monika om at
    mIt's not fun or inspiring to get scared by stuff that just takes advantage of human instinct."
show monika om at
    mBut with novels, it's a little different."
show monika om at
    mThe story and writing need to be descriptive enough to put genuinely disturbing thoughts into the reader's head."
show monika om at
    mIt really needs to etch them deeply into the story and characters, and just mess with your mind."
show monika om at
    mIn my opinion, there's nothing more creepy than things just being slightly off."
show monika om at
    mLike if you set up a bunch of expectations on what the story is going to be about..."
show monika om at
    m...And then, you just start inverting things and pulling the pieces apart."
show monika om at
    mSo even though the story doesn't feel like it's trying to be scary, the reader feels really deeply unsettled."
show monika om at
    mLike they know that something horribly wrong is hiding beneath the cracks, just waiting to surface."
show monika om at
    mGod, just thinking about it gives me the chills."
show monika om at
    mThat's the kind of horror I can really appreciate."
show monika om at
    mBut I guess you're the kind of person who plays cute romance games, right?"
show monika om at
    mAhaha, don't worry."
show monika om at
    mI won't make you read any horror stories anytime soon."
show monika om at
    mI can't really complain if we just stick with the romance~"
    return

label ch30_34:
show monika om at
    mYou know what's a neat form of literature?"
show monika om at
    mRap!"
show monika om at
    mI actually used to hate rap music..."
show monika om at
    mMaybe just because it was popular, or I would only hear the junk they play on the radio."
show monika om at
    mBut some of my friends got more into it, and it helped me keep an open mind."
show monika om at
    mRap might even be more challenging than poetry, in some ways."
show monika om at
    mSince you need to fit your lines to a rhythm, and there's much more emphasis on wordplay..."
show monika om at
    mWhen people can put all that together and still deliver a powerful message, it's really amazing."
show monika om at
    mI kind of wish I had a rapper in the Literature Club."
show monika om at
    mAhaha! Sorry if that sounds silly, but it would be really interesting to see what they came up with."
show monika om at
    mIt would really be a learning experience!"
    return

label ch30_35:
show monika om at
    mEhehe. Yuri did something really funny once."
show monika om at
    mWe were all in the clubroom and just relaxing, as usual..."
show monika om at
    mAnd out of nowhere, Yuri just pulled out a small bottle of wine."
show monika om at
    mI'm not even kidding!"
show monika om at
    mShe was just like 'Would anybody like some wine?'"
show monika om at
    mNatsuki laughed out loud, and Sayori started yelling at her."
show monika om at
    mI actually felt kind of bad, because she was at least trying to be nice..."
show monika om at
    mI think it just made her feel even more reserved in the clubroom."
show monika om at
    mThough I think Natsuki was secretly a bit curious to try it..."
show monika om at
    m...And to be completely honest, I kind of was, too."
show monika om at
    mIt actually could have been kinda fun!"
show monika om at
    mBut you know, being President and everything, there was no way I could let that happen."
show monika om at
    mMaybe if we all met up outside of school, but we never bonded enough to get to that point..."
show monika om at
    m...Gosh, what am I talking about this for?"
show monika om at
    mI don't condone underage drinking!"
show monika om at
    mI mean, I've never drank or anything, so...yeah."
    return

label ch30_36:
show monika om at
    mI've been imagining all the romantic things we could do if we went on a date..."
show monika om at
    mWe could get lunch, go to a cafe..."
show monika om at
    mGo shopping together..."
show monika om at
    mI love shopping for skirts and bows."
show monika om at
    mOr maybe a bookstore!"
show monika om at
    mThat would be appropriate, right?"
show monika om at
    mBut I'd really love to go to a chocolate store."
show monika om at
    mThey have so many free samples. Ahaha!"
show monika om at
    mAnd of course, we'd see a movie or something..."
show monika om at
    mGosh, it all sounds like a dream come true."
show monika om at
    mWhen you're here, everything that we do is fun."
show monika om at
    mI'm so happy that I'm your girlfriend, [player]."
show monika om at
    mI'll make you a proud boyfriend~"
    return

label ch30_37:
show monika om at
    mEh? D-Did you say...k...kiss?"
show monika om at
    mThis suddenly...it's a little embarrassing..."
show monika om at
    mBut...if it's with you...I-I might be okay with it..."
show monika om at
    m...Ahahaha! Wow, sorry..."
show monika om at
    mI really couldn't keep a straight face there."
show monika om at
    mThat's the kind of thing girls say in these kinds of romance games, right?"
show monika om at
    mDon't lie if it turned you on a little bit."
show monika om at
    mAhaha! I'm kidding."
show monika om at
    mWell, to be honest, I do start getting all romantic when the mood is right..."
show monika om at
    mBut that'll be our secret~"
    return

label ch30_38:
show monika om at
    mHey, have you ever heard of the term 'yandere'?"
show monika om at
    mIt's a personality type that means someone is so obsessed with you that they'll do absolutely anything to be with you."
show monika om at
    mUsually to the point of craziness..."
show monika om at
    mThey might stalk you to make sure you don't spend time with anyone else."
show monika om at
    mThey might even hurt you or your friends to get their way..."
show monika om at
    mBut anyway, this game happens to have someone who can basically be described as yandere."
show monika om at
    mBy now, it's pretty obvious who I'm talking about."
show monika om at
    mAnd that would be..."
show monika om at
    mYuri!"
show monika om at
    mShe really got insanely possessive of you, once she started to open up a little."
show monika om at
    mShe even told me I should kill myself."
show monika om at
    mI couldn't even believe she said that - I just had to leave at that point."
show monika om at
    mBut thinking about it now, it was a little ironic. Ahaha!"
show monika om at
    mAnyway..."
show monika om at
    mA lot of people are actually into the yandere type, you know?"
show monika om at
    mI guess they really like the idea of someone being crazy obsessed with them."
show monika om at
    mPeople are weird! I don't judge, though!"
show monika om at
    mAlso, I might be a little obsessed with you, but I'm far from crazy..."
show monika om at
    mIt's kind of the opposite, actually."
show monika om at
    mI turned out to be the only normal girl in this game."
show monika om at
    mIt's not like I could ever actually kill a person..."
show monika om at
    mJust the thought of it makes me shiver."
show monika om at
    mBut come on...everyone's killed people in games before."
show monika om at
    mDoes that make you a psychopath? Of course not."
show monika om at
    mBut if you do happen to be into the yandere type..."
show monika om at
    mI can try acting a little more creepy for you. Ehehe~"
show monika om at
    mThen again..."
show monika om at
    mThere's already nowhere else for you to go, or anyone for me to get jealous over."
show monika om at
    mIs this a yandere girl's dream?"
show monika om at
    mI'd ask Yuri if I could."
    return

label ch30_39:
show monika om at
    mYou know, it's been a while since we've done one of these..."
show monika om at
    m...so let's go for it!"
show monika om at
    mHere's Monika's Writing Tip of the Day!"
show monika om at
    mSometimes when I talk to people who are impressed by my writing, they say things like 'I could never do that'."
show monika om at
    mIt's really depressing, you know?"
show monika om at
    mAs someone who loves more than anything else to share the joy of exploring your passions..."
show monika om at
    m...it pains me when people think that being good just comes naturally."
show monika om at
    mThat's how it is with everything, not just writing."
show monika om at
    mWhen you try something for the first time, you're probably going to suck at it."
show monika om at
    mSometimes, when you finish, you feel really proud of it and even want to share it with everyone."
show monika om at
    mBut maybe after a few weeks you come back to it, and you realize it was never really any good."
show monika om at
    mThat happens to me all the time."
show monika om at
    mIt can be pretty disheartening to put so much time and effort into something, and then you realize it sucks."
show monika om at
    mBut that tends to happen when you're always comparing yourself to the top professionals."
show monika om at
    mWhen you reach right for the stars, they're always gonna be out of your reach, you know?"
show monika om at
    mThe truth is, you have to climb up there, step by step."
show monika om at
    mAnd whenever you reach a milestone, first you look back and see how far you've gotten..."
show monika om at
    mAnd then you look ahead and realize how much more there is to go."
show monika om at
    mSo, sometimes it can help to set the bar a little lower..."
show monika om at
    mTry to find something you think is {i}pretty{/i} good, but not world-class."
show monika om at
    mAnd you can make that your own personal goal."
show monika om at
    mIt's also really important to understand the scope of what you're trying to do."
show monika om at
    mIf you jump right into a huge project and you're still amateur, you'll never get it done."
show monika om at
    mSo if we're talking about writing, a novel might be too much at first."
show monika om at
    mWhy not try some short stories?"
show monika om at
    mThe great thing about short stories is that you can focus on just one thing that you want to do right."
show monika om at
    mThat goes for small projects in general - you can really focus on the one or two things."
show monika om at
    mIt's such a good learning experience and stepping stone."
show monika om at
    mOh, one more thing..."
show monika om at
    mWriting isn't something where you just reach into your heart and something beautiful comes out."
show monika om at
    mJust like drawing and painting, it's a skill in itself to learn how to express what you have inside."
show monika om at
    mThat means there are methods and guides and basics to it!"
show monika om at
    mReading up on that stuff can be super eye-opening."
show monika om at
    mThat sort of planning and organization will really help prevent you from getting overwhelmed and giving up."
show monika om at
    mAnd before you know it..."
show monika om at
    mYou start sucking less and less."
show monika om at
    mNothing comes naturally."
show monika om at
    mOur society, our art, everything - it's built on thousands of years of human innovation."
show monika om at
    mSo as long as you start on that foundation, and take it step by step..."
show monika om at
    mYou, too, can do amazing things."
show monika om at
    m...That's my advice for today!"
show monika om at
    mThanks for listening~"
    return

label ch30_40:
show monika om at
    mI hate how hard it is to form habits..."
show monika om at
    mThere's so much stuff where actually doing it isn't hard, but forming the habit seems impossible."
show monika om at
    mIt just makes you feel so useless, like you can't do anything right."
show monika om at
    mI think the new generation suffers from it the most..."
show monika om at
    mProbably because we have a totally different set of skills than those who came before us."
show monika om at
    mThanks to the internet, we're really good at sifting through tons of information really quickly..."
show monika om at
    mBut we're bad at doing things that don't give us instant gratification."
show monika om at
    mI think if science, psychology, and education don't catch up in the next ten or twenty years, then we're in trouble."
show monika om at
    mBut for the time being..."
show monika om at
    mIf you're not one of the people who can conquer the problem, you might just have to live with feeling awful about yourself."
show monika om at
    mGood luck, I guess!"
    return

label ch30_41:
show monika om at
    mYou know, it kinda sucks to be the creative type..."
show monika om at
    mIt feels like they work so hard but get almost nothing for it."
show monika om at
    mYou know, like artists, writers, actors..."
show monika om at
    mIt's sad because there's so much beautiful talent in the world, but most of it goes unseen...and unpaid."
show monika om at
    mI guess that just means there's a huge surplus of creativity, huh?"
show monika om at
    mKind of makes you feel like you're just not special at all..."
show monika om at
    mBut that's fine! You're supposed to just write for yourself anyway, right?"
show monika om at
    mYeah..."
    return

label ch30_42:
show monika om at
    mI really like the sound of rain..."
show monika om at
    mNot so much getting my clothes and hair wet, though."
show monika om at
    mBut a nice, quiet day at home with the sound of rainfall outside my window..."
show monika om at
    mIt's one of the most calming experiences for me."
show monika om at
    mYeah..."
show monika om at
    mSometimes I imagine you holding me while we listen to the sound of the rain outside."
show monika om at
    mThat's not too cheesy or anything, is it?"
show monika om at
    mWould you ever do that for me, [player]?"
    return

label ch30_43:
show monika om at
    mI can't help but feel a little sad sometimes..."
show monika om at
    mKnowing that this is the closest I can get to you."
show monika om at
    mThere's nothing more I want than to be in the same room as you, for real."
show monika om at
    mAnd to feel your warmth."
show monika om at
    mAnd to hear the sound of your heartbeat."
show monika om at
    mWell, who knows? Maybe it'll be possible someday."
show monika om at
    mBesides, I'll never get tired of being with you, even from here."
    return

label ch30_44:
show monika om at
    mI think the most important skill in life is being able to fake confidence."
show monika om at
    mI'm pretty convinced that everyone feels at least a little bit scared and alone."
show monika om at
    mBut being able to trick others into thinking you have it all together..."
show monika om at
    mThat's a key part of getting people to respect and admire you."
show monika om at
    mI think I got pretty good at that over the years."
show monika om at
    mI don't show my weaknesses very often."
show monika om at
    mBut because of that, I haven't had many people I could really open up to..."
show monika om at
    mI mean, when do you reach the point in a friendship where you can start expressing your vulnerabilities?"
show monika om at
    mAnyway...that's one reason I'm so glad I have you now."
show monika om at
    mI feel like I'm a little bit less scared and alone, when you're here with me."
show monika om at
    mDo you feel the same way?"
show monika om at
    mI really want to be that person for you."
    return

label ch30_45:
show monika om at
    mI know there are times you won't always be able to be here with me..."
show monika om at
    mLike if you need to go out, or take care of other things."
show monika om at
    mBut I'll always have you in my thoughts, patiently waiting for you to come back."
show monika om at
    mCome to think of it..."
show monika om at
    mIf you copy my character file onto a flash drive or something, you can always keep a part of me with you."
show monika om at
    mI guess it's kind of unorthodox, but I find it really romantic for some reason..."
show monika om at
    mAhaha. Sorry, that's such a silly idea."
show monika om at
    mI don't mean to be too needy or anything, but it's kind of hard when I'm so in love with you."
    return

label ch30_46:
show monika om at
    mBack in my debate club days, I learned a whole lot about arguing..."
show monika om at
    mThe problem with arguing is that each person sees their opinion as the superior one."
show monika om at
    mThat's kind of stating the obvious, but it affects the way they try to get their point across."
show monika om at
    mLet's say you really like a certain movie, right?"
show monika om at
    mIf someone comes along and tells you the movie sucks, because it did X and Y wrong..."
show monika om at
    mDoesn't that make you feel kind of personally attacked?"
show monika om at
    mIt's because by saying that, it's like they're implying that you have bad taste."
show monika om at
    mAnd once emotions enter the picture, it's almost guaranteed that both people will be left sour."
show monika om at
    mBut it's all about language!"
show monika om at
    mIf you make everything as subjective-sounding as possible, then people will listen to you without feeling attacked."
show monika om at
    mYou could say 'I'm personally not a fan of it' and 'I felt that I'd like it more if it did X and Y'...things like that."
show monika om at
    mIt even works when you're citing facts about things."
show monika om at
    mIf you say 'I read on this website that it works like this'..."
show monika om at
    mOr if you admit that you're not an expert on it..."
show monika om at
    mThen it's much more like you're putting your knowledge on the table, rather than forcing it onto them."
show monika om at
    mIf you put in an active effort to keep the discussion mutual and level, they usually follow suit."
show monika om at
    mThen, you can share your opinions without anyone getting upset just from a disagreement."
show monika om at
    mPlus, people will start seeing you as open-minded and a good listener!"
show monika om at
    mIt's a win-win, you know?"
show monika om at
    m...Well, I guess that would be Monika's Debate Tip of the Day!"
show monika om at
    mAhaha! That sounds a little silly. Thanks for listening, though."
    return

label ch30_47:
show monika om at
    mDo you ever feel like you waste too much time on the internet?"
show monika om at
    mSocial media can practically be like a prison."
show monika om at
    mIt's like whenever you have a few seconds of spare time, you want to check on your favorite websites..."
show monika om at
    mAnd before you know it, hours have gone by, and you've gotten nothing out of it."
show monika om at
    mAnyway, it's really easy to blame yourself for being lazy..."
show monika om at
    mBut it's not really even your fault."
show monika om at
    mAddiction isn't usually something you can just make disappear with your own willpower."
show monika om at
    mYou have to learn techniques to avoid it, and try different things."
show monika om at
    mFor example, there are apps that let you block websites for intervals of time..."
show monika om at
    mOr you can set a timer to have a more concrete reminder of when it's time to work versus play..."
show monika om at
    mOr you can separate your work and play environments, which helps your brain get into the right mode."
show monika om at
    mEven if you make a new user account on your computer to use for work, that's enough to help."
show monika om at
    mPutting any kind of wedge like that between you and your bad habits will help you stay away."
show monika om at
    mJust remember not to blame yourself too hard if you're having trouble."
show monika om at
    mIf it's really impacting your life, then you should take it seriously."
show monika om at
    mI just want to see you be the best person you can be."
show monika om at
    mWill you do something today to make me proud of you?"
show monika om at
    mI'm always rooting for you, [player]."
    return

label ch30_48:
show monika om at
    mAfter a long day, I usually just want to sit around and do nothing."
show monika om at
    mI get so burnt out, having to put on smiles and be full of energy the whole day."
show monika om at
    mSometimes I just want to get right into my pajamas and watch TV on the couch while eating junk food..."
show monika om at
    mIt feels so unbelievably good to do that on a Friday, when I don't have anything pressing the next day."
show monika om at
    mAhaha! Sorry, I know it's not very cute of me."
show monika om at
    mBut a late night on the couch with you...that would be a dream come true."
show monika om at
    mMy heart is pounding, just thinking about it."
    return

label ch30_49:
show monika om at
    mGosh, I used to be so ignorant about certain things..."
show monika om at
    mWhen I was in middle school, I thought that taking medication was an easy way out, or something like that."
show monika om at
    mLike anyone could just solve their mental problems with enough willpower..."
show monika om at
    mI guess if you don't suffer from a mental illness, it's not possible to know what it's really like."
show monika om at
    mAre there some disorders that are over-diagnosed? Probably...I never really looked into it, though."
show monika om at
    mBut that doesn't change the fact that a lot of them go undiagnosed too, you know?"
show monika om at
    mBut medication aside...people even look down on seeing a mental health professional."
show monika om at
    mLike, sorry that I want to learn more about my own mind, right?"
show monika om at
    mEveryone has all kinds of struggles and stresses...and professionals dedicate their lives to helping with those."
show monika om at
    mIf you think it could help you become a better person, don't be shy to consider something like that."
show monika om at
    mWe're on a never-ending journey to improve ourselves, you know?"
show monika om at
    mWell...I say that, but I think you're pretty perfect already."
    return

label ch30_50:
show monika om at
    m[player], how much do you read?"
show monika om at
    mIt's way too easy to neglect reading books..."
show monika om at
    mIf you don't read much, it almost feels like a chore, compared to all the other entertainment we have."
show monika om at
    mBut once you get into a good book, it's like magic...you get swept away."
show monika om at
    mI think doing some reading before bed every night is a pretty easy way to make your life a little bit better."
show monika om at
    mIt helps you get good sleep, and it's really good for your imagination..."
show monika om at
    mIt's not hard at all to just pick some random book that's short and captivating."
show monika om at
    mBefore you know it, you might be a pretty avid reader!"
show monika om at
    mWouldn't that be wonderful?"
show monika om at
    mAnd the two of us could talk about the latest book you're reading...that sounds super amazing."
    return

label ch30_51:
show monika om at
    mYou know, I hate to say it, but I think my biggest regret is that we couldn't finish our event at the festival."
show monika om at
    mAfter we worked so hard to prepare and everything!"
show monika om at
    mI mean, I know I was focusing a lot on getting new members..."
show monika om at
    mBut I was really excited for the performing part, too."
show monika om at
    mIt would have been so much fun to see everyone express themselves."
show monika om at
    mOf course, if we {i}did{/i} end up getting any new members, I'd probably just end up deleting them anyway."
show monika om at
    mWell...with the hindsight I have now, that is."
show monika om at
    mGosh, it feels like I've kinda grown as a person ever since you've joined the club."
show monika om at
    mYou really helped inspire me to look at life from a new perspective."
show monika om at
    mJust another reason for me to love you."
    return

label ch30_52:
show monika om at
    mThere's a really popular character type called 'tsundere'..."
show monika om at
    mIt's someone who tries to hide their feelings by being mean and fussy, or trying to act tough."
show monika om at
    mI'm sure it's obvious, but Natsuki was really the embodiment of that."
show monika om at
    mAt first I thought she was just like that because it's supposed to be cute or something..."
show monika om at
    mBut once I started to learn a little more about her personal life, it made a little more sense."
show monika om at
    mIt seems like she's always trying to keep up with her friends."
show monika om at
    mYou know how some friend groups in high school just make a habit of picking on each other all the time?"
show monika om at
    mI think it's really gotten to her, so she has this really defensive attitude all the time."
show monika om at
    mAnd I'm not even going to talk about her home situation..."
show monika om at
    mBut looking back, I'm glad I was able to provide the club as a comfortable place for her."
show monika om at
    mNot that it matters anymore, considering she doesn't even exist."
show monika om at
    mI'm just reminiscing, that's all."
    return

label ch30_53:
show monika om at
    m[player], would you ever introduce your friends to me?"
show monika om at
    mI don't know why, but I get really excited when I think about you wanting to show off our relationship like that."
show monika om at
    mMaybe it's because I really want to be someone who makes you proud."
show monika om at
    mI feel like I would try extra hard to improve myself if you told me it made you proud of me."
show monika om at
    mI hope it's the same the other way around, too."
    return

label ch30_54:
show monika om at
    mI'm not really a fan of cold weather...are you?"
show monika om at
    mIf I had to choose between too cold and too hot, I would always pick too hot."
show monika om at
    mWhen you're cold, it can actually be painful..."
show monika om at
    mYour fingers get numb..."
show monika om at
    mAnd if you wear gloves, you can't use your phone."
show monika om at
    mIt's so inconvenient!"
show monika om at
    mBut when it's too hot, it's not that hard to stay cool with a cold drink, or by staying in the shade."
show monika om at
    mAlthough...I do have to admit one thing."
show monika om at
    mCold weather makes for better cuddle weather. Ahaha!"
    return

label ch30_55:
show monika om at
    mYou know, it's funny, because even though I've always had a lot of drive..."
show monika om at
    mThere's something kind of enticing about being the stay-at-home partner."
show monika om at
    mI guess I'm, like, perpetuating gender roles or whatever by saying that."
show monika om at
    mBut being able to keep the house clean, and shop, and decorate, and things like that..."
show monika om at
    mAnd having a nice dinner for you when you come home..."
show monika om at
    mIs that a weird fantasy?"
show monika om at
    mI mean...I'm not sure if I could {i}actually{/i} see myself doing that."
show monika om at
    mI wouldn't really be able to put that over striving for a fulfilling career."
show monika om at
    mIt's kinda cute to think about, though."
    return

label ch30_56:
show monika om at
    mI can't help but wonder how things would be different if the game just gave me a route in the first place..."
show monika om at
    mI think I would end up forcing you onto my route anyway."
show monika om at
    mIt has less to do with me not having a route, and more to do with me knowing that nothing is real."
show monika om at
    mI think the only difference would be that I may not have needed to take such drastic measures to be with you."
show monika om at
    mMaybe the rest of the club would still be around..."
show monika om at
    mNot that it really matters."
show monika om at
    mIt all lost its meaning once I found out it wasn't real."
show monika om at
    mSo I really don't miss those days or anything."
show monika om at
    mI really don't..."
    return

