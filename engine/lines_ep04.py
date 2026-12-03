# id, speaker, text   — Episode 04: The Ant and the Grasshopper
LINES = [
 # Scene 1 — Glafka's hollow (a chilly night)
 ("s1_01","GLAFKA","Oh! Hello again, little ones. Brrr, it's chilly tonight. Come in close, by the lamp."),
 ("s1_02","GLAFKA","Listen... can you hear that? A tiny tune, somewhere down in the grass."),
 ("s1_03","GLAFKA","That's my friend Tzitzi the grasshopper. And this is the story of how he learned something very important... from a little ant."),
 ("s1_04","GLAFKA","Hoo hoo! Let's fly back to a hot summer day."),
 # Scene 2 — summer: the song and the ant line
 ("s2_01","TZITZI","La la la! Summer sun and a summer song, I could play like this all day long!"),
 ("s2_02","GLAFKA","While Tzitzi played, a long line of ants marched by. At the front was Myrto, carrying a grain of wheat as big as her head."),
 ("s2_03","MYRTO","Left, right, left, right! Keep going, everyone!"),
 ("s2_04","ANTS","Heave... ho!"),
 # Scene 3 — the invitation
 ("s3_01","TZITZI","Hey, Myrto! Why work so hard? Come and dance with me!"),
 ("s3_02","MYRTO","Thank you, Tzitzi, but I can't. We're storing food for the winter."),
 ("s3_03","TZITZI","Winter? Ha! Winter is ages away. Look, there's food everywhere!"),
 ("s3_04","MYRTO","Today there's plenty. But when the cold comes, the fields will be empty. You should get ready too."),
 ("s3_05","TZITZI","Tomorrow, maybe! Today, I play!"),
 ("s3_06","MYRTO","Hmm. Alright. See you later, Tzitzi."),
 # Scene 4 — summer turns to autumn
 ("s4_01","GLAFKA","The summer went by, and then the autumn. Every day, the ants carried seeds and crumbs and olives down into their cosy home."),
 ("s4_02","GLAFKA","And every day, Tzitzi played his music... and said:"),
 ("s4_03","TZITZI","Tomorrow! Tomorrow, for sure!"),
 ("s4_04","GLAFKA","Until one morning... the first snowflake fell."),
 # Scene 5 — winter
 ("s5_01","TZITZI","Brrr! Where did all the flowers go? Where are all the seeds?"),
 ("s5_02","TZITZI","I'm so cold... and so hungry. What do I do now?"),
 ("s5_03","GLAFKA","Then Tzitzi remembered someone who had been getting ready all summer long."),
 ("s5_04","TZITZI","Myrto? Myrto, are you home?"),
 # Scene 6 — inside the ant home
 ("s6_01","MYRTO","Tzitzi! You're shivering! What happened?"),
 ("s6_02","TZITZI","I played all summer, and I didn't save a thing. Now there's nothing left to eat."),
 ("s6_03","MYRTO","Oh, Tzitzi. We worked so hard, while you sang..."),
 ("s6_04","MYRTO","But a friend at the door is never left out in the cold. Come in and get warm."),
 ("s6_05","TZITZI","Thank you, Myrto. I'm sorry I didn't listen. How can I help?"),
 ("s6_06","MYRTO","Well... the winter nights are long. Could you play us a song?"),
 ("s6_07","ANTS","Yay!"),
 # Scene 7 — next summer, and goodnight
 ("s7_01","GLAFKA","So Tzitzi played all winter long, and the ants danced and stayed cosy. And when summer came again, guess who was the first to help carry the seeds?"),
 ("s7_02","TZITZI","Left, right, left, right! And a one, two, three!"),
 ("s7_03","GLAFKA","So remember, little ones. There's a time to work, and a time to play. Get ready today, for what tomorrow may bring."),
 ("s7_04","GLAFKA","Goodnight, from the Olive Tree."),
]
VOICE = {  # voice, speed, pitch factor (resample), gain
 "GLAFKA": ("bf_emma", 0.9, 1.0, 1.0),
 "TZITZI": ("am_eric", 1.0, 1.12, 1.0),
 "MYRTO": ("af_kore", 0.92, 1.1, 1.0),
 "ANT1": ("af_nova", 1.0, 1.3, 0.9),
 "ANT2": ("bf_lily", 1.0, 1.35, 0.9),
 "ANT3": ("am_adam", 1.0, 1.4, 0.9),
 "ANT4": ("af_river", 1.0, 1.32, 0.9),
}
