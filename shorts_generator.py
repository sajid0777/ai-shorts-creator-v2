import random
print("===== AI SHORTS CREATOR =====")
niche = input("Enter niche: ")
motivation_hooks = [
    "You are wasting your potential.",
    "Nobody talks about this anymore.",
    "This mindset is silently destroying your future.",
    "Your life changes the moment you realize this.",
    "Discipline is harder now for one reason.",
    "Most people quit right before success.",
    "You don't need motivation. You need this.",
    "This habit is ruining your productivity.",
    "Read this before you give up.",
    "The truth nobody wants to hear.",
    "You are more distracted than tired.",
    "This is why your life feels stuck.",
    "One decision can change everything.",
    "You are capable of much more.",
    "Comfort is killing your dreams."
]

money_hooks = [
    "Poor people ignore this advice.",
    "Nobody gets rich doing this.",
    "This mistake keeps people broke.",
    "Your money disappears because of this.",
    "Rich people think differently.",
    "Stop buying things that keep you poor.",
    "This skill can change your income.",
    "Most people waste years learning the wrong thing.",
    "If I had to restart from zero, I'd do this.",
    "The internet changed money forever.",
    "This is the easiest way to fall behind financially.",
    "The middle class trap nobody mentions.",
    "Your future income depends on this.",
    "Learn this before it's too late.",
    "This one habit creates financial stress."
]

fitness_hooks = [
    "This is why you aren't losing fat.",
    "Most gym beginners do this wrong.",
    "Your body changes when you understand this.",
    "Stop wasting time in the gym.",
    "This mistake destroys your progress.",
    "Nobody tells skinny people this.",
    "The hardest part of fitness isn't exercise.",
    "Your diet is secretly ruining everything.",
    "This fitness truth hurts.",
    "Train smarter, not longer.",
    "You don't need expensive supplements.",
    "This is why you stay inconsistent.",
    "The fitness industry lies about this.",
    "One workout habit changes everything.",
    "This is what real discipline looks like."
]

editing_hooks = [
    "This editing trick changes everything.",
    "Your videos feel boring because of this.",
    "Most creators edit the wrong way.",
    "This is why your retention drops.",
    "Good editing is invisible.",
    "Your first 3 seconds matter most.",
    "This transition instantly feels cinematic.",
    "Nobody explains editing this simply.",
    "This one cut keeps viewers watching.",
    "Your captions are hurting your videos.",
    "The fastest way to improve your edits.",
    "This is what viral videos do differently.",
    "Bad pacing kills great content.",
    "This tiny effect makes videos addictive.",
    "Watch this before your next edit."
]

gaming_hooks = [
    "This game mechanic is insane.",
    "Nobody expected this to happen.",
    "This moment changed the entire match.",
    "Most players never discover this.",
    "This strategy feels unfair.",
    "You are probably playing this wrong.",
    "This update changed everything.",
    "Only skilled players notice this.",
    "This is why beginners lose instantly.",
    "The rarest moment in gaming.",
    "This trick gives a huge advantage.",
    "Gaming will never feel the same again.",
    "This ending shocked everyone.",
    "One mistake cost the entire game.",
    "This is actually overpowered."
]

anime_hooks = [
    "This anime scene changed everything.",
    "Nobody was ready for this moment.",
    "The coldest anime quote ever.",
    "This character deserved better.",
    "Anime fans understand this feeling.",
    "This fight was pure cinema.",
    "The darkest anime truth.",
    "This transformation shocked everyone.",
    "One scene broke the internet.",
    "This anime is underrated.",
    "The saddest anime moment ever.",
    "This villain was actually right.",
    "This ending still hurts.",
    "Anime will never be the same after this.",
    "This character carried the entire show."
]
motivation_titles = [
    "The Truth About Discipline",
    "Why Most People Stay Average",
    "The Mindset That Changes Everything",
    "Stop Wasting Your Potential",
    "The Real Reason You Feel Lost",
    "Why Consistency Is So Hard",
    "The Habit That Changed My Life",
    "You Need To Hear This",
    "The Secret To Self Control",
    "Why Successful People Think Differently",
    "Comfort Is Destroying Your Future",
    "The Power Of Daily Discipline",
    "This Will Change Your Perspective",
    "How To Unlock Your Potential",
    "The Reality Nobody Talks About"
]

money_titles = [
    "Why Most People Stay Broke",
    "The Money Mistake Everyone Makes",
    "How Rich People Think",
    "The Skill That Makes You Valuable",
    "Stop Wasting Your Money",
    "The Internet Changed Everything",
    "The Truth About Financial Freedom",
    "This Habit Costs You Thousands",
    "Why You Need Multiple Income Streams",
    "The Middle Class Trap",
    "The Easiest Way To Fall Behind",
    "What Schools Never Teach About Money",
    "The Smartest Investment You Can Make",
    "Why Your Income Feels Stuck",
    "How To Think Like Wealthy People"
]

fitness_titles = [
    "Why You Are Not Seeing Results",
    "The Biggest Fitness Mistake",
    "How To Build Real Discipline",
    "Stop Training The Wrong Way",
    "The Truth About Fat Loss",
    "Why Consistency Beats Motivation",
    "What Beginners Need To Know",
    "The Fitness Industry Secret",
    "Train Smarter Starting Today",
    "The Habit That Builds Confidence",
    "Why Your Diet Keeps Failing",
    "The Real Key To Transformation",
    "The Fastest Way To Improve",
    "How To Stay Consistent In Fitness",
    "The Reality Of Getting Fit"
]

editing_titles = [
    "How To Edit Like A Pro",
    "The Secret Behind Viral Edits",
    "Why Your Videos Feel Boring",
    "The Power Of Good Pacing",
    "How To Make Videos More Cinematic",
    "The Editing Trick Everyone Uses",
    "How To Improve Retention Fast",
    "The First 3 Seconds Matter Most",
    "Why Great Editing Feels Invisible",
    "The Caption Style That Works",
    "How Viral Videos Keep Attention",
    "The Mistake Beginner Editors Make",
    "How To Make Addictive Videos",
    "The Secret To Better Transitions",
    "Why Your Edits Need Better Flow"
]

gaming_titles = [
    "The Most Insane Gaming Moment",
    "This Strategy Feels Unfair",
    "Why Beginners Always Lose",
    "The Craziest Comeback Ever",
    "This Update Changed Everything",
    "The Secret Trick Pro Players Use",
    "One Mistake Lost The Entire Match",
    "The Most Overpowered Mechanic",
    "What Most Players Never Discover",
    "This Gaming Moment Broke The Internet",
    "The Hardest Challenge Ever",
    "Why This Game Is So Addictive",
    "The Most Satisfying Victory",
    "How Skilled Players Think",
    "The Rarest Thing In Gaming"
]

anime_titles = [
    "The Coldest Anime Moment",
    "This Scene Changed Everything",
    "Why This Character Is Legendary",
    "The Saddest Anime Ending",
    "This Fight Was Pure Cinema",
    "The Most Underrated Anime",
    "Why Fans Love This Character",
    "The Darkest Anime Truth",
    "This Villain Was Actually Right",
    "The Most Emotional Anime Scene",
    "The Anime That Shocked Everyone",
    "Why This Transformation Was Iconic",
    "The Best Anime Quote Ever",
    "This Anime Deserves More Attention",
    "The Ending Nobody Expected"
]

motivation_hashtags = [
    "#motivation #discipline #success",
    "#mindset #selfimprovement #focus",
    "#motivationdaily #growth #consistency",
    "#successmindset #goals #inspiration",
    "#hardwork #disciplineequalsfreedom #selfgrowth"
]

money_hashtags = [
    "#money #wealth #finance",
    "#makemoneyonline #financialfreedom #business",
    "#moneytips #success #investing",
    "#wealthmindset #income #entrepreneur",
    "#sidehustle #richmindset #moneygoals"
]

fitness_hashtags = [
    "#fitness #gym #workout",
    "#fitnessmotivation #health #discipline",
    "#bodytransformation #gymmotivation #fitlife",
    "#fatloss #muscle #training",
    "#fitnessjourney #healthylifestyle #motivation"
]

editing_hashtags = [
    "#videoediting #contentcreator #editing",
    "#capcut #aftereffects #viralvideos",
    "#cinematicediting #shorts #reels",
    "#editingtips #creator #videoeditor",
    "#contentcreation #retention #viral"
]

gaming_hashtags = [
    "#gaming #gamer #videogames",
    "#gamingclips #progaming #multiplayer",
    "#gamingcommunity #pcgaming #consolegaming",
    "#viralgaming #gameplay #gamingmoments",
    "#gamingshorts #esports #gaminglife"
]

anime_hashtags = [
    "#anime #animeedit #otaku",
    "#animelover #animeclips #weeb",
    "#animefans #manga #animecommunity",
    "#animeworld #animeviral #animequotes",
    "#animeaesthetic #animevideo #animereels"
]
motivation_scripts = [
    "Most people wait for motivation before taking action. But successful people take action first, even when they don't feel like it.",
    
    "Your future is created by what you do daily. Small habits repeated every day decide where your life goes.",
    
    "Comfort feels safe, but it slowly destroys ambition. Growth only happens when you challenge yourself.",
    
    "Discipline is not punishment. It's the ability to choose your future over temporary pleasure.",
    
    "You are not tired all the time. Most of the time, you are mentally distracted and overloaded.",
    
    "Nobody is coming to save your life. The moment you realize that, everything changes.",
    
    "The difference between average and successful people is consistency. Successful people continue even when results are slow.",
    
    "Every successful person once felt lost, confused, and unmotivated. The difference is they kept moving forward.",
    
    "Your biggest enemy is not failure. It's procrastination repeated every single day.",
    
    "If you improve just one percent every day, your entire life can look different in a year."
]

money_scripts = [
    "Most people work for money their entire lives but never learn how money actually works.",
    
    "The internet created opportunities our parents never had. One skill can completely change your financial future.",
    
    "Rich people usually invest in skills and assets first, while others spend money trying to look successful.",
    
    "Your income often reflects the value of the problems you can solve.",
    
    "Financial freedom doesn't happen overnight. It starts with small smart decisions repeated consistently.",
    
    "The biggest financial mistake is depending on only one source of income.",
    
    "Many people spend years learning things that never increase their value in the real world.",
    
    "Money grows faster when you stop buying things to impress people.",
    
    "Your future lifestyle depends on the habits you build today.",
    
    "The sooner you understand delayed gratification, the faster your life changes."
]

fitness_scripts = [
    "Most people quit fitness because they expect fast results. Real transformation takes consistency and patience.",
    
    "You don't need the perfect workout plan. You need a plan you can follow consistently.",
    
    "The hardest part of fitness is not exercise. It's showing up even on days you don't feel motivated.",
    
    "Small healthy habits repeated daily create massive long-term results.",
    
    "Your body changes when your daily routine changes.",
    
    "Fitness is not only about appearance. It's about energy, confidence, and discipline.",
    
    "Many beginners waste time searching for secrets instead of mastering basics.",
    
    "Results come slower than people expect, but they also last longer than people realize.",
    
    "A strong body often creates a stronger mindset.",
    
    "Discipline in the gym usually carries over into every area of life."
]

editing_scripts = [
    "Good editing is invisible. The audience should feel the emotion without noticing every cut.",
    
    "The first few seconds decide whether viewers continue watching or scroll away.",
    
    "Fast pacing and strong visuals help maintain audience attention.",
    
    "Many creators overuse effects instead of focusing on storytelling.",
    
    "Simple edits with good timing often perform better than complicated edits.",
    
    "Captions can dramatically improve viewer retention when used correctly.",
    
    "Sound design is one of the most underrated parts of video editing.",
    
    "Every cut should have a purpose. Random transitions usually hurt the video.",
    
    "Great editing creates emotion, tension, and flow.",
    
    "Viewers remember how a video feels more than the effects used inside it."
]

gaming_scripts = [
    "Sometimes one small decision completely changes the outcome of a match.",
    
    "Skilled players often focus more on strategy than raw mechanics.",
    
    "Many beginners repeat the same mistakes without realizing it.",
    
    "Gaming becomes more enjoyable when you stop fearing failure and start learning from it.",
    
    "The rarest gaming moments are usually completely unexpected.",
    
    "Some game mechanics seem simple until experienced players fully master them.",
    
    "The difference between average and skilled players is usually decision-making speed.",
    
    "Gaming communities often discover hidden tricks developers never expected.",
    
    "Competitive games reward consistency and patience more than luck.",
    
    "The best gaming moments are the ones nobody sees coming."
]

anime_scripts = [
    "Some anime moments stay unforgettable because they connect deeply with real emotions.",
    
    "Great anime characters feel human because they struggle, fail, and grow.",
    
    "The best anime fights are not only about action. They carry emotional meaning.",
    
    "Certain anime quotes become legendary because people relate to them personally.",
    
    "Many anime stories explore loneliness, ambition, friendship, and sacrifice.",
    
    "Some villains become iconic because their motivations actually make sense.",
    
    "Anime can inspire people in ways they never expect.",
    
    "The most emotional scenes are often the quietest ones.",
    
    "Many underrated anime contain some of the strongest storytelling.",
    
    "Anime becomes memorable when viewers emotionally connect with the journey."
]
if niche.lower() == "motivation":
    hook=random.choice(motivation_hooks)
    title=random.choice(motivation_titles)
    hashtags=random.choice(motivation_hashtags)
    script=random.choice(motivation_scripts)

elif niche.lower() == "money":
    hook=random.choice(money_hooks)
    title=random.choice(money_titles)
    script=random.choice(money_scripts)
    hashtags=random.choice(money_hashtags)

elif niche.lower() == "fitness":
    hook=random.choice(fitness_hooks)
    title=random.choice(fitness_titles)
    script=random.choice(fitness_scripts)
    hashtags=random.choice(fitness_hashtags)

elif niche.lower() == "editing":
    hook=random.choice(editing_hooks)
    title=random.choice(editing_titles)
    script=random.choice(editing_scripts)
    hashtags=random.choice(editing_hashtags)

elif niche.lower() == "gaming":
    hook=random.choice(gaming_hooks)
    title=random.choice(gaming_titles)
    script=random.choice(gaming_scripts)
    hashtags=random.choice(gaming_hashtags)

elif niche.lower() == "anime":
    hook=random.choice(anime_hooks)
    title=random.choice(anime_titles)
    script=random.choice(anime_scripts)
    hashtags=random.choice(anime_hashtags)
else:
    print("Invalid niche entered.")
    exit()

print(f"HOOK : \n{hook}")
print()
print(f"TITLE : \n{title}.")
print()
print(f"HASHTAGS : \n{hashtags}")
print()
print(f"SCRIPT : \n{script}")

