execute unless entity @e[type=minecraft:marker,tag=iceagone_spot,tag=!iceagone_used] run tag @e[type=minecraft:marker,tag=iceagone_spot] remove iceagone_used
tag @e[type=minecraft:marker,tag=iceagone_spot,tag=!iceagone_used,sort=random,limit=1] add iceagone_pick
tag @a[tag=iceagone_alive,tag=!iceagone_placed,sort=random,limit=1] add iceagone_now
tp @a[tag=iceagone_now] @e[type=minecraft:marker,tag=iceagone_spot,tag=iceagone_pick,limit=1]
tag @a[tag=iceagone_now] add iceagone_placed
tag @a remove iceagone_now
tag @e[type=minecraft:marker,tag=iceagone_spot,tag=iceagone_pick] add iceagone_used
tag @e[type=minecraft:marker,tag=iceagone_spot,tag=iceagone_pick] remove iceagone_pick
