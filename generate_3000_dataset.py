import json

feelings = [

"sad","very sad","extremely sad",

"lonely","very lonely","alone",

"stressed","very stressed","over stressed",

"happy","very happy","excited",

"anxious","very anxious","nervous",

"tired","very tired","exhausted",

"angry","very angry","frustrated",

"worried","very worried","overthinking",

"depressed","very depressed","low",

"confused","very confused","lost",

"hopeless","very hopeless",

"motivated","very motivated",

"calm","peaceful",

"relaxed","comfortable",

"upset","very upset",

"hurt","emotionally hurt"

]


patterns=[

"I feel {}",

"I am {}",

"I feel very {}",

"I feel extremely {}",

"why am I {}",

"today I feel {}",

"right now I feel {}",

"I feel {} today",

"I feel {} everyday",

"I feel {} always",

"I feel {} often",

"I feel {} sometimes",

"I feel {} at night",

"I feel {} in morning",

"I feel {} suddenly",

"I feel {} without reason",

"I feel {} again",

"I feel {} recently",

"I feel {} these days",

"I feel {} continuously",

"I think I am {}",

"I believe I am {}",

"I remain {}",

"I stay {}",

"I become {}",

"I get {}",

"I get {} easily",

"I am feeling {}",

"I am feeling very {}",

"I am feeling extremely {}",

"I am becoming {}",

"I keep feeling {}",

"I started feeling {}",

"I stopped feeling {}",

"I hate being {}",

"I don't like being {}",

"I am too {}",

"I am very {}",

"I am extremely {}",

"I am always {}",

"I am often {}",

"I am sometimes {}",

"I am rarely {}",

"I feel little {}",

"I feel too {}",

"I feel strongly {}",

"I feel deeply {}",

"I feel slightly {}",

"I feel kind of {}",

"I feel so {}",

"I feel really {}"

]


answers={

"sad":"I am sorry you feel sad. Talking helps.",

"very sad":"I am sorry you feel sad. You are not alone.",

"extremely sad":"You deserve support and care.",

"lonely":"You are not alone.",

"very lonely":"Try reaching out to someone.",

"alone":"Talking helps loneliness.",

"stressed":"Try relaxation.",

"very stressed":"Take deep breaths.",

"over stressed":"Take breaks and rest.",

"happy":"That is wonderful.",

"very happy":"Great to hear.",

"excited":"Excitement is good.",

"anxious":"Slow breathing helps.",

"very anxious":"Try calming exercises.",

"nervous":"Nervousness is normal.",

"tired":"Rest is important.",

"very tired":"You need rest.",

"exhausted":"Take care of yourself.",

"angry":"Take deep breaths.",

"very angry":"Try calming down slowly.",

"frustrated":"Take a short break.",

"worried":"Talking helps.",

"very worried":"Try to relax.",

"overthinking":"Focus on present.",

"depressed":"You matter.",

"very depressed":"Support is important.",

"low":"Better days come.",

"confused":"Take your time.",

"very confused":"Think calmly.",

"lost":"It is okay to feel lost.",

"hopeless":"Things improve.",

"very hopeless":"Stay hopeful.",

"motivated":"Keep going.",

"very motivated":"That is great.",

"calm":"Calmness is good.",

"peaceful":"Peace is healthy.",

"relaxed":"Relaxation helps.",

"comfortable":"That is good.",

"upset":"Talking helps.",

"very upset":"Take deep breaths.",

"hurt":"Healing takes time.",

"emotionally hurt":"Be kind to yourself."

}



dataset=[]


for feeling in feelings:

    for pattern in patterns:

        q=pattern.format(feeling)

        a=answers[feeling]

        dataset.append({

        "question":q,

        "answer":a

        })


data={"data":dataset}



with open("training_data.json","w") as f:

    json.dump(data,f,indent=2)


print("3000+ Dataset Generated")